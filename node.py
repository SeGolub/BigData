import os
from typing import Any, Dict, Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

NODE_ID = os.environ.get("NODE_ID", "node-unknown")
store: Dict[str, Any] = {}

class PutRequest(BaseModel):
    key: str
    value: Any

@app.put("/put")
def put_item(body: PutRequest):
    store[body.key] = body.value
    return {"ok": True, "node": NODE_ID, "key": body.key}

@app.get("/get")
def get_item(key: str):
    if key not in store:
        raise HTTPException(status_code=404)
    return {"ok": True, "node": NODE_ID, "key": key, "value": store[key]}
