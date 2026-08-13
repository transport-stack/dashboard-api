#!/usr/bin/env python
# coding: utf-8
import logging
import os
from dotenv import load_dotenv

load_dotenv()

# ELK CREDENTIALS
ELK_SECRET_TOKEN = str(os.getenv("ELK_SECRET_TOKEN"))
ELK_SERVER_URL = str(os.getenv("ELK_SERVER_URL"))
ELASTIC_APM_ENABLED = False

try:
    ELASTIC_APM_ENABLED = os.getenv("ELASTIC_APM_ENABLED")
    if ELASTIC_APM_ENABLED.lower() == "true":
        ELASTIC_APM_ENABLED = True
    else:
        ELASTIC_APM_ENABLED = False
except Exception:
    print("ELASTIC_APM_ENABLED .env read error")

LOGGING_LEVEL = os.getenv("LOGGING_LEVEL", "INFO")
DEBUG_STR = str(os.getenv("DEBUG")).lower()

if DEBUG_STR == "true":
    DEBUG = True
else:
    DEBUG = False

ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "localhost 127.0.0.1 172.31.2.112 172.31.14.151").split(" ")

# ELK V2
ELASTICSEARCH_V2_SERVER_URL = str(os.getenv("ELASTICSEARCH_V2_SERVER_URL"))
ELASTICSEARCH_V2_API_KEY = str(os.getenv("ELASTICSEARCH_V2_API_KEY"))

# basic url checks
if ELK_SERVER_URL[-1] == "/":
    ELK_SERVER_URL = ELK_SERVER_URL[:-1]

# it should not be none
if ELASTICSEARCH_V2_SERVER_URL is None or ELASTICSEARCH_V2_API_KEY is None:
    raise Exception("ELASTICSEARCH_V2 credentials are empty")

logger = logging.getLogger("env_main")
logger.setLevel(LOGGING_LEVEL)


# set logging level
logging_level = logging.INFO
if LOGGING_LEVEL.upper() == "CRITICAL":
    logging_level = logging.CRITICAL
elif LOGGING_LEVEL.upper() == "ERROR":
    logging_level = logging.ERROR
elif LOGGING_LEVEL.upper() == "WARNING":
    logging_level = logging.WARNING
elif LOGGING_LEVEL.upper() == "INFO":
    logging_level = logging.INFO
elif LOGGING_LEVEL.upper() == "DEBUG":
    logging_level = logging.DEBUG
elif LOGGING_LEVEL.upper() == "DEBUGV":
    logging_level = 9
elif LOGGING_LEVEL.upper() == "NOTSET":
    logging_level = logging.NOTSET

logging.basicConfig(
    # level=logging_level,
    format="%(name)s - %(asctime)s - %(levelname)s - %(message)s",
    datefmt="%d-%b-%y %H:%M:%S",
)


def print_env_variables():
    # print basic environment variables for this code
    logger.info("*" * 40)
    logger.info("*" * 40)

    logger.info("-" * 40)

    logger.info("{:>24}: {}".format("DEBUG", DEBUG))
    logger.info("{:>24}: {}".format("LOGGING_LEVEL", LOGGING_LEVEL))
    logger.info("{:>24}: {}".format("ALLOWED_HOSTS", ALLOWED_HOSTS))

    logger.info("*" * 40)
    logger.info("*" * 40)


print_env_variables()

# main
if __name__ == "__main__":
    print_env_variables()
