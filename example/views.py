import os

from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from airboxhq import Airbox, AirboxError, MessageReceivedEvent, WebhookVerificationError, verify_webhook

client = Airbox(api_key=os.environ["AIRBOX_API_KEY"])


def send_text(request):
    try:
        data = client.messages.send_text(
            to="+77011234567",
            body="Hello! Your order #1042 is ready, and you can pick it up today until 8 pm.",
            channel="whatsapp",
            idempotency_key="order-1042",
        )
    except AirboxError as error:
        return JsonResponse({"error": str(error)}, status=502)

    return JsonResponse(data)


@csrf_exempt
@require_POST
def webhook(request):
    try:
        event = verify_webhook(request.body, request.headers)
    except WebhookVerificationError:
        return HttpResponse(status=400)

    if isinstance(event, MessageReceivedEvent):
        print(event.data["from"], event.data.get("text", {}).get("body"))

    return HttpResponse(status=200)
