from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from . import views

urlpatterns = [
    path('', views.api_home, name='api-home'),
    path('auth/login/', obtain_auth_token, name='login'),
    path('events/', views.event_list, name='event-list'),
    path('events/<int:event_id>/', views.event_detail, name='event-detail'),
    path('events/<int:event_id>/register/', views.event_register, name='event-register'),
    path('register/', views.user_register, name='user-register'),
    path('my-registrations/', views.my_registrations, name='my-registrations'),
    path('my-registrations/<int:registration_id>/', views.registration_detail, name='registration-detail')
]