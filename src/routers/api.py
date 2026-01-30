import json

from fastapi import APIRouter, UploadFile, File, Body, HTTPException
from typing import Optional, Dict, Any
from src.schema.index import HealthPayload
from src.es_client import (
    get_es_client,
    list_service_names,
    latest_doc,
    index_health_doc,
    ES_INDEX,
)


router = APIRouter()
es = get_es_client()


@router.get("/healthcheck")
def healthcheck():
    services = list_service_names(es)

    if not services:
        raise HTTPException(status_code=404, detail="No services found")

    statuses = {}

    down_services = []

    for service in services:
        doc = latest_doc(es, service)
        status = doc.get("service_status") if doc else "UNKNOWN"
        statuses[service] = status
        if status != "UP":
            down_services.append(service)

    app_status = "DOWN" if down_services else "UP"

    return {
        "application_name": "rbcapp1",
        "application_status": app_status,
        "services": statuses,
        "down_services": down_services
    }


@router.post("/add")
async def add(
    file: Optional[UploadFile] = File(default=None),
):
    if file is None:
        raise HTTPException(
            status_code=400, detail="Please provide JSON file")

    if file is not None:
        raw = (await file.read()).decode("utf-8")
        try:
            payload_dict = json.loads(raw)
        except json.JSONDecodeError:
            raise HTTPException(status_code=400, detail="Invalid JSON file")

    payload = HealthPayload.model_validate(payload_dict)

    index_health_doc(es, payload.model_dump(by_alias=True))
    return {"ok": True, "index": ES_INDEX}


@router.get("/healthcheck/{serviceName}")
def healthcheck_service(serviceName: str):
    doc = latest_doc(es, serviceName)
    if not doc:
        raise HTTPException(
            status_code=404, detail=f"No data found for service {serviceName}")
    return {
        "service_name": doc.get("service_name", serviceName),
        "service_status": doc.get("service_status", "DOWN"),
        "host_name": doc.get("host_name"),
        "timestamp": doc.get("@timestamp"),
    }
