"""System endpoints: the welcome root and the health probe."""

from drf_spectacular.utils import extend_schema
from rest_framework.decorators import api_view
from rest_framework.request import Request
from rest_framework.response import Response

from .serializers import HealthSerializer, MessageSerializer


@extend_schema(responses=MessageSerializer, tags=["system"])
@api_view(["GET"])
def root(request: Request) -> Response:
    """Welcome message."""
    return Response({"message": "Hello from Laravel Cloud"})


@extend_schema(responses=HealthSerializer, tags=["system"])
@api_view(["GET"])
def health(request: Request) -> Response:
    """Health check used by the platform's uptime probe."""
    return Response({"status": "ok"})
