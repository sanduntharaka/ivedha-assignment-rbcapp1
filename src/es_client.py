import os
from elasticsearch import Elasticsearch
from typing import List, Optional, Dict, Any

ES_URL = os.getenv("ES_URL", "http://localhost:9200")
ES_INDEX = os.getenv("ES_INDEX", "rbcapp1-health")


def get_es_client() -> Elasticsearch:
    return Elasticsearch(ES_URL)


def ensure_index(es: Elasticsearch) -> None:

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


def index_health_doc(es: Elasticsearch, doc: Dict[str, Any]) -> None:
    ensure_index(es)
    es.index(index=ES_INDEX, document=doc)


def list_service_names(es: Elasticsearch) -> List[str]:
    ensure_index(es)
    res = es.search(
        index=ES_INDEX,
        size=0,
        aggs={"services": {"terms": {"field": "service_name", "size": 50}}},
    )
    return [b["key"] for b in res["aggregations"]["services"]["buckets"]]


def latest_doc(es: Elasticsearch, service_name: str) -> Optional[Dict[str, Any]]:
    ensure_index(es)
    res = es.search(
        index=ES_INDEX,
        size=1,
        sort=[{"@timestamp": {"order": "desc"}}],
        query={"term": {"service_name": service_name}},
    )
    hits = res.get("hits", {}).get("hits", [])
    return hits[0]["_source"] if hits else None
