from datetime import datetime, timezone
from uuid import uuid4
import time


def format_as_iso_8601(dt: datetime) -> str:
    """Formats datetime as ISO 8601 UTC with millisecond precision, e.g. 2020-03-30T12:15:17.705Z.

    Timezone-aware datetimes are converted to UTC. Naive datetimes are assumed to already be UTC.
    """
    if dt.tzinfo is not None:
        dt = dt.astimezone(timezone.utc)
    milliseconds = dt.microsecond // 1000
    return f"{dt:%Y-%m-%dT%H:%M:%S}.{milliseconds:03d}Z"


def build_log_record() -> str:
    """Builds log record with current date formatted as iso 8601 and random UUID v4"""

    now_dt = datetime.now(timezone.utc)
    iso_now = format_as_iso_8601(now_dt)
    return f"{iso_now}: {uuid4()}"


if __name__ == "__main__":
    try:
        while True:
            print(build_log_record(), flush=True)
            time.sleep(5)
    except KeyboardInterrupt:
        print("Shutting application down...")
