from django.http import JsonResponse
from .models import Event, Registration
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

def api_home(request):
    return JsonResponse({
        "message": "Event Registration API",
        "status": "running"
    })

def event_list(request):
    events = Event.objects.all()

    data = [
        {
            "id": event.id,
            "title": event.title,
            "description": event.description,
            "date": event.date.isoformat(),
            "venue": event.venue,
            "capacity": event.capacity
        }
        for event in events
    ]

    return JsonResponse({"events": data})

def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    return JsonResponse({
        "id": event.id,
        "title": event.title,
        "description": event.description,
        "date": event.date.isoformat(),
        "venue": event.venue,
        "capacity": event.capacity
    })
    

@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def event_register(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    if Registration.objects.filter(
        user=request.user,
        event=event
    ).exists():
        return Response({
            "message": "You are already registered for this event."
        }, status=status.HTTP_409_CONFLICT)
    registered_count = Registration.objects.filter(
        event=event
    ).count()
    if registered_count >= event.capacity:
        return Response({
            "message": "Sorry, this event is already full."
        }, status=status.HTTP_409_CONFLICT)
    registration = Registration.objects.create(
        user=request.user,
        event=event
    )
    return Response({
        "message": f"Successfully registered for {event.title}!",
        "registration_id": registration.id
    }, status=status.HTTP_201_CREATED)
    
@api_view(['POST'])
def user_register(request):
    username = request.data.get('username')
    email = request.data.get('email', '')
    password = request.data.get('password')

    if not username or not password:
        return Response({
            "error": "Username and password are required."
        }, status=status.HTTP_400_BAD_REQUEST)
    if User.objects.filter(username=username).exists():
        return Response({
            "error": "Username already exists."
        }, status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.create_user(
        username=username,
        email=email,
        password=password
    )
    token, created = Token.objects.get_or_create(user=user)
    return Response({
        "message": "User registered successfully.",
        "username": user.username,
        "token": token.key
    }, status=status.HTTP_201_CREATED)
    

@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def my_registrations(request):

    registrations = Registration.objects.filter(
        user=request.user
    ).select_related('event').order_by('-registered_at')

    data = [
        {
            "registration_id": registration.id,
            "registered_at": registration.registered_at.isoformat(),
            "event": {
                "id": registration.event.id,
                "title": registration.event.title,
                "description": registration.event.description,
                "date": registration.event.date.isoformat(),
                "venue": registration.event.venue,
                "capacity": registration.event.capacity
            }
        }
        for registration in registrations
    ]

    return Response({
        "registrations": data
    }, status=status.HTTP_200_OK)
    
@api_view(['DELETE'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def registration_detail(request, registration_id):

    registration = get_object_or_404(
        Registration,
        id=registration_id,
        user=request.user
    )

    registration.delete()

    return Response({
        "message": "Registration cancelled successfully."
    }, status=status.HTTP_200_OK)
