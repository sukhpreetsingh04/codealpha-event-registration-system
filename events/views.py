from django.http import JsonResponse
from .models import Event
from django.shortcuts import get_object_or_404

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
        "date": event.date,
        "venue": event.venue,
        "capacity": event.capacity
    })