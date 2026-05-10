from rest_framework import serializers

class EmailTaskSerializer(serializers.Serializer):
    email = serializers.EmailField()
    subject = serializers.CharField(required=False, allow_blank=True)

class DelayTaskSerializer(serializers.Serializer):
    text = serializers.CharField()