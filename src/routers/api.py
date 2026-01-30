import json

from fastapi import APIRouter, UploadFile, File, Body, HTTPException
from typing import Optional, Dict, Any
from src.schema.index import HealthPayload
from src.es_client import get_es_client, get_es_index, ES_INDEX

router = APIRouter()
es = get_es_client()
get_es_index(es)


@router.get("/healthcheck")
def healthcheck():
    return {"status": "OK"}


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

    es.index(index=ES_INDEX, document=payload.model_dump(by_alias=True))
    return {"ok": True, "index": ES_INDEX}
