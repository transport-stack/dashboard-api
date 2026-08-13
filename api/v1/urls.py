# from django.urls import path
#
# from api.views import get_raw_data_view, get_es_data_view, schedule_master_proxy, route_stops_shapes, \
#     generate_json_file_for_routes
#
# urlpatterns = [
#     path("raw/<vid>/<sd>/<ed>", get_raw_data_view, name="get_raw_data_view"),
#     path("es/<index>/", get_es_data_view, name="get_es_data"),
#     path("proxy/schedule_master", schedule_master_proxy, name="schedule_master_proxy"),
#     path("find_route", route_stops_shapes, name="route_stops_shapes"),
#     path("generate_route_json", generate_json_file_for_routes, name="generate_json_file_for_routes")
# ]

# urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter

from api.v1.views.elasticsearc_proxy_api import ElasticsearchProxyViewSet

router = DefaultRouter()
router.register(r'es', ElasticsearchProxyViewSet, basename='elasticsearch')

urlpatterns = [
    path('', include(router.urls)),
]
