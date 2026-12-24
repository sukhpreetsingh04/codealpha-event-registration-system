from django.http import JsonResponse
from .models import Event, Registration
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt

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
    
@csrf_exempt
def event_register(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return JsonResponse({
                "error": "Authentication required."
            }, status=401)

        registration, created = Registration.objects.get_or_create(
            user=request.user,
            event=event
        )
        if not created:
            return JsonResponse({
                "message": "You are already registered for this event."
            }, status=409)
        return JsonResponse({
            "message": f"Successfully registered for {event.title}!",
            "registration_id": registration.id
        }, status=201)
    return JsonResponse({
        "error": "Invalid request method. Please use POST."
    }, status=405)