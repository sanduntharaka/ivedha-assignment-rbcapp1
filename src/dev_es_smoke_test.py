from datetime import datetime, timezone
from es_client import get_es_client, get_es_index, ES_INDEX


def main():
    es = get_es_client()
    get_es_index(es)

    doc = {
        "service_name": "httpd",
        "service_status": "UP",
        "host_name": "dev-host",
        "application_name": "rbcapp1",
        "@timestamp": datetime.now(timezone.utc).isoformat(),
    }

    res = es.index(index=ES_INDEX, document=doc)
    doc_id = res["_id"]
    print("✅ indexed doc id:", doc_id)

    got = es.get(index=ES_INDEX, id=doc_id)
    print("✅ fetched back:", got["_source"])

    # latest query test
    q = es.search(
        index=ES_INDEX,
        size=1,
        query={"term": {"service_name": "httpd"}},
        sort=[{"@timestamp": {"order": "desc"}}],
    )
    hits = q["hits"]["hits"]
    print("✅ latest search hit:", hits[0]["_source"] if hits else None)


if __name__ == "__main__":
    main()
