from django.contrib import admin
from django.http import JsonResponse
from django.urls import path, include
from django.conf import settings
from modules.env_main import DEBUG
from drf_spectacular.utils import extend_schema
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)
from django.contrib.auth import views as auth_views
from api.views import login_view, logout_view

urlpatterns = [
    path("healthcheck/", lambda request: JsonResponse({"status": "ok"})),
    path("admin/", admin.site.urls),
    path('api/v1/', include('api.v1.urls')),
    path('api/v2/', include('api.v2.urls')),

    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
]

urlpatterns += [
    path(f"api/schema", SpectacularAPIView.as_view(), name="schema"),
    path(
        f"api/docs",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path(
        f"api/schema/redoc",
        SpectacularRedocView.as_view(url_name="schema"),
        name="redoc",
    ),
]
