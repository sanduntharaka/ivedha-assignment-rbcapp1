import json
import socket
import subprocess
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

SERVICES = {
    "httpd": "httpd",
    "rabitMQ": "rabbitmq-server",
    "postgresql": "postgresql",
}

LOG_DIR = BASE_DIR / 'out' / 'logs'


def ensure_log_dir():
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Log directory ensured at {LOG_DIR}")


def is_service_active(unit_name: str) -> bool:
    """If systemd service is active, return True, else False."""
    try:
        result = subprocess.run(
            ["systemctl", "is-active", unit_name],
            capture_output=True,
            text=True,
            check=False
        )
        return result.stdout.strip() == "active"
    except FileNotFoundError:
        return False


def main() -> None:
    ensure_log_dir()

    host_name = socket.gethostname()
    now = datetime.now(timezone.utc)

    timestamp = now.strftime("%Y%m%dT%H%M%SZ")

    for service_name, unit in SERVICES.items():
        up = is_service_active(unit)

        payload = {
            "@timestamp": now.isoformat(),
            "service_name": service_name,
            "service_status": "UP" if up else "DOWN",
            "host_name": host_name,
        }

        file_path = LOG_DIR / f"{service_name}-status-{timestamp}.json"
        file_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

        print(f"Wrote status for {service_name} to {file_path}")


if __name__ == "__main__":
    main()
