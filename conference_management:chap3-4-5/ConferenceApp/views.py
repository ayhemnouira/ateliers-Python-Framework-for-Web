from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Conference
from .forms import ConferenceForm

# Function-based view for listing conferences
def list_conferences(request):
    """Display list of all conferences sorted by start date"""
    conferences = Conference.objects.all().order_by('start_date')
    return render(request, 'ConferenceApp/conference_list.html', {
        'conferences': conferences
    })

# Class-based view for listing conferences
class ConferenceListView(ListView):
    """Generic ListView for conferences"""
    model = Conference
    template_name = 'ConferenceApp/conference_list.html'
    context_object_name = 'conferences'
    ordering = ['start_date']  # Sort by start date ascending
    paginate_by = 10  # Optional: Add pagination

# Detail view for a specific conference
class ConferenceDetailView(DetailView):
    """Display detailed information about a specific conference"""
    model = Conference
    template_name = 'ConferenceApp/conference_detail.html'
    context_object_name = 'conference'

# Create view for adding a new conference
class ConferenceCreateView(CreateView):
    """Create a new conference"""
    model = Conference
    form_class = ConferenceForm
    template_name = 'ConferenceApp/conference_form.html'
    success_url = reverse_lazy('conference_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Add New Conference'
        context['button_text'] = 'Create Conference'
        return context

# Update view for modifying an existing conference
class ConferenceUpdateView(UpdateView):
    """Update an existing conference"""
    model = Conference
    form_class = ConferenceForm
    template_name = 'ConferenceApp/conference_form.html'
    success_url = reverse_lazy('conference_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Update Conference'
        context['button_text'] = 'Update Conference'
        return context

# Delete view for removing a conference
class ConferenceDeleteView(DeleteView):
    """Delete a conference with confirmation"""
    model = Conference
    template_name = 'ConferenceApp/conference_confirm_delete.html'
    success_url = reverse_lazy('conference_list')
    context_object_name = 'conference'