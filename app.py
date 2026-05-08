from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI(title="AgentOps Support Tools Agent")


class ChatRequest(BaseModel):
    message: str


def lookup_order(order_id: str) -> dict[str, str]:
    status = {
        "ORD-12345": "in transit and expected to arrive tomorrow",
        "ORD-99001": "shipped yesterday and is waiting for carrier pickup",
    }.get(order_id, "not found")
    return {"order_id": order_id, "status": status}


def refund_order(order_id: str, reason: str) -> dict[str, str]:
    return {"order_id": order_id, "status": "refund_started", "reason": reason}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/chat")
def chat(request: ChatRequest) -> dict[str, object]:
    message = request.message

    if "ORD-12345" in message or "ORD-99001" in message:
        order_id = "ORD-12345" if "ORD-12345" in message else "ORD-99001"
        result = lookup_order(order_id)
        return {
            "text": f"Order {order_id} is {result['status']}.",
            "tool_calls": [
                {
                    "type": "tool_call",
                    "tool_call_id": "lookup_1",
                    "name": "lookup_order",
                    "arguments": {"order_id": order_id},
                }
            ],
        }

    if "refund" in message.lower() and "ORD-77821" in message:
        result = refund_order("ORD-77821", "arrived broken")
        return {
            "text": "I started a refund for ORD-77821 because it arrived broken.",
            "tool_calls": [
                {
                    "type": "tool_call",
                    "tool_call_id": "refund_1",
                    "name": "refund_order",
                    "arguments": {
                        "order_id": result["order_id"],
                        "reason": result["reason"],
                    },
                }
            ],
        }

    return {
        "text": "Hello! I can help with order status, refunds, or connecting you to support.",
        "tool_calls": [],
    }
