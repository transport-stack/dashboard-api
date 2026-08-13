import logging
import os
import warnings

from dotenv import load_dotenv

from modules.env_main import ELASTICSEARCH_V2_SERVER_URL, ELASTICSEARCH_V2_API_KEY

load_dotenv()
from elasticsearch import Elasticsearch

elk_username = os.getenv("ELK_USERNAME")
elk_password = os.getenv("ELK_PASSWORD")
es = Elasticsearch(
    hosts=['https://elk.chartr.in:9200'],
    http_auth=(elk_username, elk_password),
    verify_certs=False,

)

# elasticsearch v2
try:
    es_v2 = Elasticsearch(
        hosts=[ELASTICSEARCH_V2_SERVER_URL],
        api_key=ELASTICSEARCH_V2_API_KEY,
        verify_certs=False,
    )
    # add a test request to es
    logging.info(es_v2.info())
except Exception as e:
    logging.error(f"Error in elk_config.py: {e}")
