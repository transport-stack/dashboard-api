from django.http import HttpResponse
from django.urls import path, include

from api.views import get_raw_data_view, get_es_data_view, schedule_master_proxy, route_stops_shapes, \
    generate_json_file_for_routes


def healthcheck_view(request):
    return HttpResponse("OK", content_type="text/plain", status=200)


urlpatterns = [
    path('health/', healthcheck_view, name='health'), #TODO: remove later
    path(f"healthcheck", healthcheck_view, name="healthcheck"),
    path("raw/<vid>/<sd>/<ed>", get_raw_data_view, name="get_raw_data_view"),
    path("es/<index>/", get_es_data_view, name="get_es_data"),
    path("proxy/schedule_master", schedule_master_proxy, name="schedule_master_proxy"),
    path("find_route", route_stops_shapes, name="route_stops_shapes"),
    path("generate_route_json", generate_json_file_for_routes, name="generate_json_file_for_routes"),

    # Include v1 and v2 URLs
    path('', include('api.v1.urls'))

]
