from django.urls import path
from .views import StartDelayTaskView, StartTaskView

urlpatterns = [
    path("send-email/", StartTaskView.as_view({"post": "create"})),
    path("delay-task/", StartDelayTaskView.as_view({"post": "create"})),
]