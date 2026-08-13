# views.py
import logging
from json import JSONDecodeError

from drf_spectacular.utils import extend_schema, OpenApiExample
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
import requests

from modules.es_api.elk_config import es_v2
from modules.serializers import JSONInputSerializer


class ElasticsearchProxyViewSet(viewsets.ViewSet):

    @extend_schema(
        request=JSONInputSerializer,  # Define this serializer for your POST body
        responses=None,  # Define this serializer for your response
        examples=[
            OpenApiExample(
                "Example es-delhi-kpi-distance-speed-v01",
                summary="Example for es-delhi-kpi-distance-speed-v01",
                request_only=True,
                value={}
            ),
            OpenApiExample(
                "Example es-delhi-kpi-fleet-utilisation-v01",
                summary="Example for es-delhi-kpi-fleet-utilisation-v01",
                request_only=True,
                value={}
            ),
            OpenApiExample(
                "Example es-delhi-kpi-trip-actual-scheduled-adherence-v01",
                summary="Example for es-delhi-kpi-trip-actual-scheduled-adherence-v01",
                request_only=True,
                value={}
            ),
            # ... Repeat for each index ...
            OpenApiExample(
                "Example es-delhi-gtfs-static-historic-v01",
                summary="Example for es-delhi-gtfs-static-historic-v01",
                request_only=True,
                value={}
            ),
            OpenApiExample(
                "Example es-delhi-kpi-schedule-vs-actual-distance-v01",
                summary="Example for es-delhi-kpi-schedule-vs-actual-distance-v01",
                request_only=True,
                value={}
            ),
            OpenApiExample(
                "Example es-delhi-raw-gps-v01",
                summary="Example for es-delhi-raw-gps-v01",
                request_only=True,
                value={}
            ),
            OpenApiExample(
                "Example es-delhi-gtfs-realtime-v01",
                summary="Example for es-delhi-gtfs-realtime-v01",
                request_only=True,
                value={}
            ),
            OpenApiExample(
                "Example es-delhi-kpi-route-comparison-actual-scheduled-v01",
                summary="Example for es-delhi-kpi-route-comparison-actual-scheduled-v01",
                request_only=True,
                value={}
            ),
            OpenApiExample(
                "Example es-keys-hashmap-v01",
                summary="Example for es-keys-hashmap-v01",
                request_only=True,
                value={}
            ),
            OpenApiExample(
                "Example es-delhi-all-fleet-v01",
                summary="Example for es-delhi-all-fleet-v01",
                request_only=True,
                value={}
            ),
            OpenApiExample(
                "Example es-delhi-all-fleet-historic-v01",
                summary="Example for es-delhi-all-fleet-historic-v01",
                request_only=True,
                value={}
            ),
            OpenApiExample(
                "Example es-delhi-inshedding-outshedding-v01",
                summary="Example for es-delhi-inshedding-outshedding-v01",
                request_only=True,
                value={}
            ),
            OpenApiExample(
                "Example es-delhi-schedule-data-v01",
                summary="Example for es-delhi-schedule-data-v01",
                request_only=True,
                value={}
            ),
            OpenApiExample(
                "Example es-delhi-gtfs-static-v01",
                summary="Example for es-delhi-gtfs-static-v01",
                request_only=True,
                value={}
            ),
            OpenApiExample(
                "Example es-delhi-gtfs-static-historic-v01",
                summary="Example for es-delhi-gtfs-static-historic-v01",
                request_only=True,
                value={}
            )
        ],
    )
    @action(detail=False, methods=['post'], url_path='search/(?P<index>[^/.]+)')
    def search(self, request, index=None):
        """
        Proxy search to Elasticsearch using the es_v2 instance
        """

        try:
            search_query = request.data

        except JSONDecodeError as e:
            logging.error(f"JSON parse error: {e}")
            return Response({"error": "Invalid JSON format."}, status=400)
        except Exception as e:
            logging.error(f"Error in Elasticsearch query: {e}")
            return Response({"error": "An error occurred during the search."}, status=500)

        try:
            response = es_v2.search(index=index,
                                    body=search_query,
                                    request_timeout=60
                                    )
            return Response(response)
        except Exception as e:
            logging.error(f"Error in Elasticsearch query: {e}")
            return Response({"error": str(e)}, status=500)
