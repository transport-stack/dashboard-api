import json

from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from modules.constants import ResponseMessageEnum, custom_error_response
from modules.data_api.raw_data_api import get_raw_data
from modules.es_api.elk_config import es
from django.http import HttpResponse
import requests
from cachetools import LRUCache
import zipfile
from django.http import JsonResponse
from django.core import serializers
from django.contrib.auth.decorators import login_required

import os
from .models import Agency

from drf_spectacular.utils import extend_schema
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.csrf import csrf_exempt


@extend_schema(
    responses={200: 'Login successful', 400: 'Invalid credentials'},
    request=None,  # Specify the request schema if needed
    summary='User Login',
    description='Authenticate user and create a session.'
)
@csrf_exempt
def login_view(request):
    if request.method == 'POST':
        body = json.loads(request.body)
        username = body.get('username')
        password = body.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return JsonResponse({'message': 'Login successful'})
        else:
            return JsonResponse({'error': 'Invalid credentials'}, status=400)
    return JsonResponse({'error': 'POST request required'}, status=400)


@extend_schema(
    responses={200: 'Logged out successfully'},
    summary='User Logout',
    description='Logout the user and destroy the session.'
)
def logout_view(request):
    logout(request)
    return JsonResponse({'message': 'Logged out successfully'})


@api_view(['GET'])
def get_raw_data_view(request, vid=None, sd=None, ed=None):
    try:
        data = None
        data = get_raw_data(vid=vid, sd=sd, ed=ed)
        return Response(
            {"message": ResponseMessageEnum.SUCCESS,
             "description": "",
             "data": data
             },
            status=status.HTTP_200_OK,
        )
    except Exception as e:
        return custom_error_response(_description=f"{e}")


@api_view(['POST'])
def get_es_data_view(request, index):
    try:
        payload = json.loads(request.body)
        data = es.search(index=index, body=payload)
        return Response(
            {"message": ResponseMessageEnum.SUCCESS,
             "description": "",
             "data": data
             },
            status=status.HTTP_200_OK,
        )
    except Exception as e:
        return custom_error_response(_description=f"{e}")


@api_view(["GET"])
def schedule_master_proxy(request):
    try:
        url = "http://143.110.182.192:8090/depot_tool_duty_master.txt"
        response = requests.get(url)
        return HttpResponse(response)
    except Exception as e:
        return custom_error_response(_description=f"{e}")


def parse_csv(data):
    lines = data.split("\n")
    headers = lines[0].split(",")
    data_arr = []

    for index, line in enumerate(lines):
        if (index == 0):
            continue
        if line.strip():
            line_map = {}
            current_line = line.split(",")
            for i, head in enumerate(headers):
                if i < len(current_line):
                    line_map[head] = current_line[i]
            data_arr.append(line_map)

    return data_arr


cache = LRUCache(maxsize=20)


@api_view(["POST"])
def route_stops_shapes(request):
    try:
        body = request.body.decode("utf-8")
        data = json.loads(body)
        route = data["route"]
        agency = data["agency"].upper()
        route_data = Agency.objects.filter(agency_name=agency, route_name=route)
        serialized_data = serializers.serialize('json', route_data)
        parsed_data = json.loads(serialized_data)
        extracted_data = {}
        for entry in parsed_data:
            fields = entry["fields"]
            extracted_data["shape"] = json.loads(fields["route_shape"])
            extracted_data["stops"] = json.loads(fields["route_stops"])
        return JsonResponse(extracted_data, safe=False)
    except Exception as e:
        return custom_error_response(_description=f"{e}")


@api_view(["GET"])
def generate_json_file_for_routes(req):
    try:
        route_data = cache.get("master_route_data")
        if not route_data:
            files = ["api\\GTFS_data\\routes.txt", "api\\GTFS_data\\shapes.txt", "api\\GTFS_data\\stop_times.txt",
                     "api\\GTFS_data\\trips.txt", "api\\GTFS_data\\stops.txt"]
            raw_data = {}
            for file in files:
                key = file.split('\\')[2].split(".")[0]
                file_to_read = open(file)
                file_content = file_to_read.read()
                parsed_file = parse_csv(file_content)
                raw_data[key] = parsed_file

            route_map = {}
            for route in raw_data["routes"]:
                route_id = route["route_id"]
                agency_id = route["agency_id"]
                trip_ids = []
                shape_id = ""
                for trip in raw_data["trips"]:
                    if (trip["route_id"] == route_id):
                        trip_ids.append(trip["trip_id"])
                        shape_id = trip["shape_id"]
                shape = [shape for shape in raw_data["shapes"] if shape['shape_id'] == shape_id]

                stop_times = [stop for stop in raw_data["stop_times"] if stop["trip_id"] in trip_ids]

                stop_ids = [stop["stop_id"] for stop in stop_times]

                stops = [stop for stop in raw_data["stops"] if stop["stop_id"] in stop_ids]

                if agency_id not in route_map:
                    route_map[agency_id] = {}
                if route_id not in route_map[agency_id]:
                    route_map[agency_id][route["route_long_name"]] = {}
                route_map[agency_id][route["route_long_name"]] = {'stops': tuple(stops), 'shape': tuple(shape)}
            route_data = route_map

        json_data = json.dumps(route_data, indent=4)
        script_dir = "api\GTFS_data"
        file_name = 'data.json'
        file_path = os.path.join(script_dir, file_name)
        with open(file_path, 'w') as file:
            file.write(json_data)

        return Response("success")

    except Exception as e:

        return custom_error_response(_description=f"{e}")
