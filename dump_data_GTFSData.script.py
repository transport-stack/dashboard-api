import json
import sqlite3
import os
from django.conf import settings

database_path = os.path.join(settings.BASE_DIR, 'db.sqlite3')

conn = sqlite3.connect(database_path)
cursor = conn.cursor()

with open('api\GTFS_data\data.json') as file:
    data = json.load(file)

# cursor.execute("DROP TABLE IF EXISTS api_agency")

for agency_name, agency_data in data.items():
    for route_name, route_data in agency_data.items():
        route_shape = json.dumps(route_data['shape'])
        route_stops = json.dumps(route_data['stops'])
        cursor.execute("INSERT INTO api_agency (agency_name, route_shape, route_stops, route_name) VALUES (?, ?, ?,?)",
                       (agency_name, route_shape, route_stops, route_name))

conn.commit()
conn.close()