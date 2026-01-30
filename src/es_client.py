import os
from elasticsearch import Elasticsearch

ES_URL = os.getenv("ES_URL", "http://localhost:9200")
ES_INDEX = os.getenv("ES_INDEX", "rbcapp1-health")


def get_es_client() -> Elasticsearch:
    return Elasticsearch(ES_URL)


def get_es_index(es: Elasticsearch) -> None:

    if es.indices.exists(index=ES_INDEX):
        return

    es.indices.create(
        index=ES_INDEX,
        mappings={
            "properties": {
                "service_name": {"type": "keyword"},
                "service_status": {"type": "keyword"},
                "host_name": {"type": "keyword"},
            }
        }

    )
