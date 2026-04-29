from rest_framework import serializers


class RouteRequestSerializer(serializers.Serializer):
    start_location = serializers.CharField(required=True)
    finish_location = serializers.CharField(required=True)