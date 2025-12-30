from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from xray.context import xray_context
from demo_pipeline.pipeline import run_pipeline

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

STORE = {}

@app.post("/execute")
def execute():
    with xray_context() as xray:
        run_pipeline(xray)
    execution = xray.get_execution()
    STORE[execution.execution_id] = execution
    return execution
