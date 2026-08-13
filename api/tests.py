import json

from django.test import TestCase
import unittest
import requests


class TestESAPI(unittest.TestCase):

    def setUp(self):
        pass

    def test_api_v1_es_index(self):
        url = "http://127.0.0.1:8000/api/v1/es/.ds-production-route-assignment-*"

        payload = json.dumps({
            "query": {
                "bool": {
                    "must": [
                        {
                            "term": {
                                "route_info.vid": "DL1PC9075"
                            }
                        },
                        {
                            "range": {
                                "route_info.timestamp": {
                                    "gte": "2023-04-05T11:41:59+05:30",
                                    "lte": "2023-04-05T15:41:59+05:30"
                                }
                            }
                        }
                    ]
                }
            }
        })
        headers = {
            'Authorization': 'Basic YXBpX3VzZXI6TmZVJkZha3B6VF4ybW40NHc1VUgzKW0kNHVXZWU=',
            'Content-Type': 'application/json',
            'Cookie': 'csrftoken=JSVJzqC52eW8UAmBnnfrDoisvsz6QnA7pa5ZCgN542kuitc6YhMUP1EZvpMCeMv8'
        }

        response = requests.request("POST", url, headers=headers, data=payload)

        print(response.text)
        self.assertEqual(response.status_code, 200, "Response Code should be 200")
        return response


if __name__ == "__main__":
    unittest.main()

# Create your tests here.

