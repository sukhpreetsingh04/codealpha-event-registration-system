from django.http import JsonResponse

def api_home(request):
    return JsonResponse({
        "message": "Event Registration API",
        "status": "running"
    })


def event_list(request):
    return JsonResponse({
        "events": []
    })


def event_detail(request, event_id):
    return JsonResponse({
        "event_id": event_id,
        "message": "Event details endpoint"
    })