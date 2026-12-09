import os

from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from airboxhq import Airbox
from standardwebhooks.webhooks import Webhook

client = Airbox(api_key=os.environ["AIRBOX_API_KEY"])


def send_text(request):
    data = client.messages.send_text(
        to="+77011234567",
        body="Hello! Your order #1042 is ready, and you can pick it up today until 8 pm.",
        channel="whatsapp",
        idempotency_key="order-1042",
    )
    return JsonResponse(data)


@csrf_exempt
@require_POST
def webhook(request):
    signer = Webhook(os.environ["WEBHOOK_SECRET"])

    try:
        event = signer.verify(request.body, dict(request.headers))
    except Exception:
        return HttpResponse(status=400)

    if event["type"] == "message.received":
        print(event["data"]["from"], event["data"].get("text", {}).get("body"))

    return HttpResponse(status=200)
