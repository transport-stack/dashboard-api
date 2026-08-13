from django.db import models

class Agency(models.Model):
    route_name = models.CharField(max_length=255, default="")
    agency_name = models.CharField(max_length=255)
    route_shape = models.TextField()
    route_stops = models.TextField()
