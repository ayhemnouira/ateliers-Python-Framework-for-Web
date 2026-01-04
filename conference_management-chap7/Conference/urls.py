from django.urls import path
from . import views

urlpatterns = [
    path('', views.ConferenceListView.as_view(), name='conference_list'),
    path('conference/<int:pk>/', views.ConferenceDetailView.as_view(), name='conference_detail'),
    path('conference/add/', views.ConferenceCreateView.as_view(), name='conference_add'),
    path('conference/<int:pk>/edit/', views.ConferenceUpdateView.as_view(), name='conference_edit'),
    path('conference/<int:pk>/delete/', views.ConferenceDeleteView.as_view(), name='conference_delete'),
    path('conference/<int:pk>/reserve/', views.reserve_conference, name='conference_reserve'),
    path('my-reservations/', views.my_reservations, name='my_reservations'),
]