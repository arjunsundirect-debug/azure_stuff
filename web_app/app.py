from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

app = FastAPI()


class Event(BaseModel):
    eventId: str
    userId: str
    amount: float

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/events", status_code=202)
def create_event(event: Event):

    logging.info(
        f"Received Event: eventId={event.eventId}, userId={event.userId}, amount={event.amount}"
    )

    if event.amount <= 0:
        logging.error(
            f"Invalid amount for eventId={event.eventId}"
        )

        raise HTTPException(
            status_code=400,
            detail="amount must be greater than 0"
        )

    return {
        "status": "accepted",
        "eventId": event.eventId
    }