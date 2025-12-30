# xray/models.py
from pydantic import BaseModel
from typing import Any, Dict, List
from datetime import datetime

class XRayStep(BaseModel):
    name: str
    input: Dict[str, Any]
    output: Dict[str, Any] | None = None
    reasoning: str | None = None
    metadata: Dict[str, Any] = {}
    timestamp: datetime = datetime.utcnow()

class XRayExecution(BaseModel):
    execution_id: str
    steps: List[XRayStep] = []
