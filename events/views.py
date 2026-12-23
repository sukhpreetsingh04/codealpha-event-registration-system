from django.http import JsonResponse
from .models import Event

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
            "date": event.date,
            "venue": event.venue,
            "capacity": event.capacity
        }
        for event in events
    ]

    return JsonResponse({"events": data})

def event_detail(request, event_id):
    return JsonResponse({
        "event_id": event_id,
        "message": "Event details endpoint"
    })