from rest_framework import serializers


class JSONInputSerializer(serializers.Serializer):
    # This field will accept any JSON object
    data = serializers.JSONField()
