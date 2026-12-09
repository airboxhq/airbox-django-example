from django.urls import path

from . import views

urlpatterns = [
    path("send-text", views.send_text),
    path("webhooks", views.webhook),
]
