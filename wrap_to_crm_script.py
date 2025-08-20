#Simple script for CRM connectivity

from fastapi import FastAPI, Request
import requests

app = FastAPI()

LANGFLOW_URL = "http://localhost:7860/api/v1/run"
FLOW_ID = "697fe1a4-efd6-43ea-9915-bc8be0169036"

@app.post("/crm-query")
async def crm_query(request: Request):
    body = await request.json()
    user_input = body.get("query", "")

    response = requests.post(
        f"{LANGFLOW_URL}/{FLOW_ID}",
        json={
            "input_value": user_input,
            "output_type": "chat",
            "input_type": "chat"
        }
    )

    return {"crm_response": response.json()}