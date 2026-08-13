# Description: This module is used to get raw data from elasticsearch
import json

from modules.es_api.elk_config import es


def get_raw_data(vid, sd, ed):
    # url = "https://elk.chartr.in:9200//_search"

    payload = {
        "query": {
            "bool": {
                "must": [
                    {
                        "term": {
                            "route_info.vid": vid
                        }
                    },
                    {
                        "range": {
                            "route_info.timestamp": {
                                "gte": sd,
                                "lte": ed
                            }
                        }
                    }
                ]
            }
        }
    }

    results = es.search(index=".ds-production-route-assignment-*", body=payload)

    return results


if __name__ == '__main__':
    print(get_raw_data("DL1PC9075", "2023-04-05T11:41:59+05:30", "2023-04-05T15:41:59+05:30"))
