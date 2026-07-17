"""The versioned greetings API: list, create, and fetch-by-id.

Uses DRF `APIView` classes (rather than a ModelViewSet) because the data lives
in an in-memory store, not the ORM. `@extend_schema` annotations give
drf-spectacular the request/response shapes for accurate OpenAPI docs.
"""

from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import GreetingCreateSerializer, GreetingSerializer
from .store import store


class GreetingList(APIView):
    @extend_schema(
        responses=GreetingSerializer(many=True),
        tags=["greetings"],
        summary="List all greetings",
    )
    def get(self, request: Request) -> Response:
        return Response(store.list())

    @extend_schema(
        request=GreetingCreateSerializer,
        responses={201: GreetingSerializer},
        tags=["greetings"],
        summary="Create a greeting",
    )
    def post(self, request: Request) -> Response:
        serializer = GreetingCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        greeting = store.create(serializer.validated_data["text"])
        return Response(greeting, status=status.HTTP_201_CREATED)


class GreetingDetail(APIView):
    @extend_schema(
        responses={200: GreetingSerializer, 404: None},
        tags=["greetings"],
        summary="Get a greeting by id",
    )
    def get(self, request: Request, greeting_id: int) -> Response:
        greeting = store.get(greeting_id)
        if greeting is None:
            return Response(
                {"detail": "Greeting not found."},
                status=status.HTTP_404_NOT_FOUND,
            )
        return Response(greeting)
