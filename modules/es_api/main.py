from elasticsearch import Elasticsearch

# Connect to Elasticsearch instance
es = Elasticsearch([{'host': 'https://elk.chartr.in', 'port': 9200}])

# Define the bus number you want to search for
bus_number = "DL1PC9367"

# Build the query
query = {
    "query": {
        "match": {
            "route_info.vid.keyword": bus_number
        }
    }
}

# Search for documents with the given bus number
results = es.search(index="depot_data", body=query)

# Print the results
print(results)
