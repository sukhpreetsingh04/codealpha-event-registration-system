from django.urls import path
from . import views

urlpatterns = [
    path('', views.api_home, name='api-home'),
    path('events/', views.event_list, name='event-list'),
    path('events/<int:event_id>/', views.event_detail, name='event-detail'),
    path('events/<int:event_id>/register/', views.event_register, name='event-register'),
]