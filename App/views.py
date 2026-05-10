from rest_framework.mixins import CreateModelMixin
from rest_framework.viewsets import GenericViewSet
from rest_framework.response import Response
from rest_framework import status
from .serializers import EmailTaskSerializer, DelayTaskSerializer
from .tasks import delay_task, send_email_task


class StartTaskView(CreateModelMixin, GenericViewSet):
    serializer_class = EmailTaskSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data.get("email")
        subject = serializer.validated_data.get("subject")

        if not email:
            return Response(
                {"error": "Email is required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        send_email_task.delay(email, subject)

        return Response(
            {"message": "Email task has been started."},
            status=status.HTTP_200_OK
        )

class StartDelayTaskView(CreateModelMixin, GenericViewSet):
    serializer_class = DelayTaskSerializer
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        text = serializer.validated_data.get("text")
        if not text:
            return Response({"error": "Text is required."}, status=status.HTTP_400_BAD_REQUEST)

        delay_task.delay(text)
        return Response({"message": "Delay task has been started."}, status=status.HTTP_200_OK)