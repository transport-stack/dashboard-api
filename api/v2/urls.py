# urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter

from api.v2.views.elasticsearc_proxy_api import ElasticsearchProxyViewSet

router = DefaultRouter()
router.register(r'es', ElasticsearchProxyViewSet, basename='elasticsearch')

urlpatterns = [
    path('', include(router.urls)),
]
