"""Root URL configuration.

Wires the system endpoints (/, /health), the versioned greetings API, and the
OpenAPI schema + interactive docs served by drf-spectacular.
"""

from django.urls import path
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)

from hello import greetings, views

urlpatterns = [
    # System
    path("", views.root, name="root"),
    path("health", views.health, name="health"),
    # Greetings API (v1)
    path("api/v1/greetings", greetings.GreetingList.as_view(), name="greeting-list"),
    path(
        "api/v1/greetings/<int:greeting_id>",
        greetings.GreetingDetail.as_view(),
        name="greeting-detail",
    ),
    # OpenAPI schema + docs
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path(
        "api/redoc/",
        SpectacularRedocView.as_view(url_name="schema"),
        name="redoc",
    ),
]
