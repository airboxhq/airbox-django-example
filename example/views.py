import os

from django.http import JsonResponse
from airboxhq import Airbox

client = Airbox(api_key=os.environ["WHATSAPP_API_KEY"])


def send_text(request):
    data = client.messages.send(
        to="+77011234567",
        channel="whatsapp",
        type="text",
        text={
            "body": "Hello! Your order #1042 is ready, and you can pick it up today until 8 pm.",
        },
        idempotency_key="order-1042",
    )
    return JsonResponse(data)
