"""DRF serializers.

These are what drf-spectacular introspects to build the OpenAPI schema, so the
request/response shapes shown in Swagger UI and ReDoc come straight from here.
"""

from rest_framework import serializers


class GreetingSerializer(serializers.Serializer):
    """A greeting as returned by the API."""

    id = serializers.IntegerField(read_only=True)
    text = serializers.CharField()


class GreetingCreateSerializer(serializers.Serializer):
    """The request body accepted when creating a greeting."""

    text = serializers.CharField(
        max_length=280,
        help_text="The greeting message to store.",
    )


class MessageSerializer(serializers.Serializer):
    """Simple `{ "message": ... }` response (used by the root endpoint)."""

    message = serializers.CharField()


class HealthSerializer(serializers.Serializer):
    """Health-check response consumed by the platform probe."""

    status = serializers.CharField()
