import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import RelayState
from django.views.decorators.http import require_GET


@csrf_exempt
def get_sensor_data(request):

    if request.method == "POST":
        data = json.loads(request.body)

        value = data.get("sensor")
        print("Sensor value:", value)

        return JsonResponse({
            "status": "received",
            "sensor": value
        })

    return JsonResponse({"error": "POST required"})


@require_GET
def send_sensor_data(request):

    # relay = RelayState.objects.first()

    # if relay is None:
    #     relay = RelayState.objects.create(relay=0)

    data = {
        "relay": "hello"
    }

    return JsonResponse(data)    
    
    
        
# def send_sensor_data(request, data):
#     relay = RelayState.objects.first()
#     if relay is None:
#         relay = RelayState.objects.create(relay=0)
#     data = {
#         "relay": relay.relay
#     }
    