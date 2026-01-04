from django.urls import path
from . import views

urlpatterns = [
    # List conferences
    path('', views.ConferenceListView.as_view(), name='conference_list'),
    
    # Conference detail
    path('<int:pk>/', views.ConferenceDetailView.as_view(), name='conference_detail'),
    
    # Add conference
    path('add/', views.ConferenceCreateView.as_view(), name='conference_add'),
    
    # Update conference
    path('<int:pk>/update/', views.ConferenceUpdateView.as_view(), name='conference_update'),
    
    # Delete conference
    path('<int:pk>/delete/', views.ConferenceDeleteView.as_view(), name='conference_delete'),
]