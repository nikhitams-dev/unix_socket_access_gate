from flask import Flask, render_template
import os

from config import APP_NAME, LOG_FILE

app = Flask(__name__)


@app.route("/")
def dashboard():

    logs = []

    if os.path.exists(LOG_FILE):
        try:
            with open(LOG_FILE, "r", encoding="utf-8") as file:
                lines = file.readlines()[-100:]

            for line in reversed(lines):

                parts = line.strip().split(" | ", 2)

                if len(parts) != 3:
                    continue

                timestamp, level, message = parts

                if "GRANTED" in message:
                    status = "GRANTED"
                elif "DENIED" in message:
                    status = "DENIED"
                else:
                    continue

                details = {}

                for item in message.split("|"):
                    item = item.strip()

                    if "=" in item:
                        key, value = item.split("=", 1)
                        details[key.strip()] = value.strip()

                logs.append({
                    "timestamp": timestamp,
                    "pid": details.get("PID", "-"),
                    "uid": details.get("UID", "-"),
                    "gid": details.get("GID", "-"),
                    "role": details.get("ROLE", "-"),
                    "action": details.get("ACTION", "-"),
                    "status": status
                })

        except OSError as error:
            print("Log reading error:", error)

    granted = sum(
        1 for item in logs
        if item["status"] == "GRANTED"
    )

    denied = sum(
        1 for item in logs
        if item["status"] == "DENIED"
    )

    total = granted + denied

    return render_template(
        "index.html",
        app_name=APP_NAME,
        logs=logs,
        granted=granted,
        denied=denied,
        total=total
    )


if __name__ == "__main__":

    print("\n======================================")
    print("       SOCKET GUARD DASHBOARD")
    print("======================================")
    print("Dashboard: http://127.0.0.1:5000")
    print("======================================\n")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )