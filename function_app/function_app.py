import json
import logging
from datetime import datetime, timezone

import azure.functions as func

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)


# POST /api/events
@app.route(route="events", methods=["POST"])
def events(req: func.HttpRequest) -> func.HttpResponse:
    try:
        body = req.get_json()
    except ValueError:
        return func.HttpResponse(
            "Invalid JSON",
            status_code=400
        )

    body["receivedAt"] = (
        datetime.now(timezone.utc)
        .isoformat()
        .replace("+00:00", "Z")
    )

    logging.info("Event received")

    return func.HttpResponse(
        json.dumps(body),
        mimetype="application/json",
        status_code=200
    )


# Timer Trigger: every 5 minutes
@app.timer_trigger(
    schedule="0 */5 * * * *",
    arg_name="timer",
    run_on_startup=False
)
def heartbeat(timer: func.TimerRequest) -> None:
    utc_now = datetime.now(timezone.utc).isoformat()

    logging.info(
        f"Heartbeat executed at {utc_now}"
    )

    if timer.past_due:
        logging.warning("Timer execution was delayed")