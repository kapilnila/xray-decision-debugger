# xray/recorder.py
import uuid
from .models import XRayExecution, XRayStep

class XRayRecorder:
    def __init__(self):
        self.execution = XRayExecution(
            execution_id=str(uuid.uuid4())
        )

    def step(self, name, *, input, output=None, reasoning=None, metadata=None):
        step = XRayStep(
            name=name,
            input=input,
            output=output,
            reasoning=reasoning,
            metadata=metadata or {}
        )
        self.execution.steps.append(step)

    def get_execution(self):
        return self.execution
