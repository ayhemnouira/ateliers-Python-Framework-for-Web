from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse_lazy
from django.utils import timezone
from .models import Conference, Reservation
from .forms import ConferenceForm

class ConferenceListView(ListView):
    model = Conference
    template_name = 'conferences/list.html'
    context_object_name = 'conferences'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = Conference.objects.all().order_by('start_date')
        category = self.request.GET.get('category')
        if category:
            queryset = queryset.filter(category_id=category)
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from Category.models import Category
        context['categories'] = Category.objects.all()
        return context

class ConferenceDetailView(DetailView):
    model = Conference
    template_name = 'conferences/detail.html'
    context_object_name = 'conference'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['reservations'] = Reservation.objects.filter(
            conference=self.object
        ).select_related('participant')
        
        if self.request.user.is_authenticated:
            context['user_reservation'] = Reservation.objects.filter(
                conference=self.object,
                participant=self.request.user
            ).first()
        return context

class NotChercheurMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.participant_category != 'chercheur'
    
    def handle_no_permission(self):
        messages.error(self.request, 'Les chercheurs ne peuvent pas manipuler les conférences.')
        return redirect('conference_list')

class ConferenceCreateView(LoginRequiredMixin, NotChercheurMixin, CreateView):
    model = Conference
    form_class = ConferenceForm
    template_name = 'conferences/form.html'
    success_url = reverse_lazy('conference_list')
    
    def form_valid(self, form):
        messages.success(self.request, 'Conférence créée avec succès.')
        return super().form_valid(form)

class ConferenceUpdateView(LoginRequiredMixin, NotChercheurMixin, UpdateView):
    model = Conference
    form_class = ConferenceForm
    template_name = 'conferences/form.html'
    success_url = reverse_lazy('conference_list')
    
    def form_valid(self, form):
        messages.success(self.request, 'Conférence modifiée avec succès.')
        return super().form_valid(form)

class ConferenceDeleteView(LoginRequiredMixin, NotChercheurMixin, DeleteView):
    model = Conference
    template_name = 'conferences/confirm_delete.html'
    success_url = reverse_lazy('conference_list')
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Conférence supprimée avec succès.')
        return super().delete(request, *args, **kwargs)

@login_required
def reserve_conference(request, pk):
    conference = get_object_or_404(Conference, pk=pk)
    
    # Vérifier si l'utilisateur a déjà réservé
    existing_reservation = Reservation.objects.filter(
        participant=request.user,
        conference=conference
    ).first()
    
    if existing_reservation:
        messages.warning(request, 'Vous avez déjà réservé cette conférence.')
        return redirect('conference_detail', pk=pk)
    
    # Vérifier le nombre de réservations du jour
    today_reservations = Reservation.objects.filter(
        participant=request.user,
        reservation_date=timezone.now().date()
    ).count()
    
    if today_reservations >= 3:
        messages.error(request, 'Vous ne pouvez réserver que 3 conférences maximum par jour.')
        return redirect('conference_detail', pk=pk)
    
    # Créer la réservation
    Reservation.objects.create(
        participant=request.user,
        conference=conference
    )
    
    messages.success(request, 'Réservation effectuée avec succès.')
    return redirect('conference_detail', pk=pk)

@login_required
def my_reservations(request):
    reservations = Reservation.objects.filter(
        participant=request.user
    ).select_related('conference').order_by('-reservation_date')
    
    return render(request, 'conferences/my_reservations.html', {
        'reservations': reservations
    })