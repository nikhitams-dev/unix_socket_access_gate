import os
import socket
import struct
import json
import logging
import stat
import threading

from config import (
    APP_NAME,
    SOCKET_PATH,
    BUFFER_SIZE,
    LOG_DIR,
    LOG_FILE,
    LOG_FORMAT,
    LOG_LEVEL,
    ROLES,
    ALLOWED_UIDS
)

# ==========================================
# LOGGING CONFIGURATION
# ==========================================

os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=getattr(logging, LOG_LEVEL),
    format=LOG_FORMAT
)

logger = logging.getLogger(APP_NAME)


# ==========================================
# UNIX SOCKET ACCESS GATE SERVER
# ==========================================

class AccessGateServer:

    def __init__(self):
        self.server = None
        self.running = False

    # --------------------------------------
    # Get actual client credentials
    # --------------------------------------

    def get_peer_credentials(self, connection):

        credentials = connection.getsockopt(
            socket.SOL_SOCKET,
            socket.SO_PEERCRED,
            struct.calcsize("3i")
        )

        pid, uid, gid = struct.unpack("3i", credentials)

        return pid, uid, gid

    # --------------------------------------
    # Determine client role
    # --------------------------------------

    def get_client_role(self, uid):

        return ALLOWED_UIDS.get(uid, "guest")

    # --------------------------------------
    # Check permissions
    # --------------------------------------

    def authorize(self, role, action):

        permissions = ROLES.get(role, [])

        return action in permissions

    # --------------------------------------
    # Send JSON response
    # --------------------------------------

    def send_response(
        self,
        connection,
        status,
        message,
        extra=None
    ):

        response = {
            "status": status,
            "message": message
        }

        if extra:
            response.update(extra)

        connection.sendall(
            (json.dumps(response) + "\n").encode()
        )

    # --------------------------------------
    # Retrieve recent security logs
    # --------------------------------------

    def get_recent_logs(self, limit=20):

        records = []

        if not os.path.exists(LOG_FILE):
            return records

        try:

            with open(
                LOG_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                lines = file.readlines()[-limit:]

            for line in reversed(lines):

                records.append(line.strip())

        except OSError as error:

            logger.error(
                "Unable to retrieve logs: %s",
                error
            )

        return records

    # --------------------------------------
    # Handle client request
    # --------------------------------------

    def handle_client(self, connection):

        try:

            pid, uid, gid = self.get_peer_credentials(
                connection
            )

            role = self.get_client_role(uid)

            # Receive complete newline-terminated request
            data = b""

            while b"\n" not in data:
                chunk = connection.recv(BUFFER_SIZE)

                if not chunk:
                    break

                data += chunk

                if len(data) > BUFFER_SIZE:
                    raise ValueError("Request too large")

            if not data:
                return

            request = json.loads(
                data.split(b"\n", 1)[0].decode()
            )

            if not isinstance(request, dict):
                raise ValueError("Invalid request format")

            action = request.get("action")

            if not isinstance(action, str):
                raise ValueError("Invalid action")

            # Validate requested action
            if action not in (
                "read",
                "write",
                "delete",
                "view_logs"
            ):
                raise ValueError("Unsupported action")

            # Check authorization
            if self.authorize(role, action):

                logger.info(
                    "GRANTED | PID=%s UID=%s GID=%s ROLE=%s ACTION=%s",
                    pid, uid, gid, role, action
                )

                # Special feature: View actual logs
                if action == "view_logs":

                    recent_logs = self.get_recent_logs()

                    self.send_response(
                        connection,
                        "success",
                        "Access Granted: Security logs retrieved",
                        {
                            "logs": recent_logs,
                            "count": len(recent_logs)
                        }
                    )

                else:

                    self.send_response(
                        connection,
                        "success",
                        f"Access Granted: {action}"
                    )

            else:

                logger.warning(
                    "DENIED | PID=%s UID=%s GID=%s ROLE=%s ACTION=%s",
                    pid, uid, gid, role, action
                )

                self.send_response(
                    connection,
                    "denied",
                    f"Access Denied: {action}"
                )

        except (
            json.JSONDecodeError,
            ValueError
        ) as error:

            logger.warning(
                "Invalid client request: %s",
                error
            )

            try:
                self.send_response(
                    connection,
                    "error",
                    "Invalid request"
                )
            except OSError:
                pass

        except OSError as error:

            logger.error(
                "Socket error: %s",
                error
            )

        finally:

            connection.close()

    # --------------------------------------
    # Start server
    # --------------------------------------

    def start(self):

        if not hasattr(socket, "SO_PEERCRED"):
            raise RuntimeError(
                "SO_PEERCRED is supported only on Linux"
            )

        self.server = socket.socket(
            socket.AF_UNIX,
            socket.SOCK_STREAM
        )

        try:

            info = os.lstat(SOCKET_PATH)

            if not stat.S_ISSOCK(info.st_mode):
                raise RuntimeError(
                    "Socket path exists but is not a socket"
                )

            if info.st_uid != os.getuid():
                raise PermissionError(
                    "Existing socket is not owned by this user"
                )

            os.unlink(SOCKET_PATH)

        except FileNotFoundError:
            pass

        try:

            self.server.bind(SOCKET_PATH)

            os.chmod(SOCKET_PATH, 0o600)

            self.server.listen(10)

            self.running = True

            logger.info("Access Gate Server Started")

            print("\n" + "=" * 48)
            print("       UNIX SOCKET ACCESS GATE")
            print("=" * 48)
            print(" Server Status : RUNNING")
            print(" Socket Path   :", SOCKET_PATH)
            print(" Security      : PEER CREDENTIALS")
            print(" Authorization : ROLE BASED ACCESS")
            print(" Log Service   : ENABLED")
            print("=" * 48)
            print("Waiting for client connections...\n")

            while self.running:

                connection, _ = self.server.accept()

                client_thread = threading.Thread(
                    target=self.handle_client,
                    args=(connection,),
                    daemon=True
                )

                client_thread.start()

        except KeyboardInterrupt:

            print("\nServer stopping...")

        finally:

            self.stop()

    # --------------------------------------
    # Stop server
    # --------------------------------------

    def stop(self):

        self.running = False

        if self.server:

            self.server.close()
            self.server = None

        try:
            os.unlink(SOCKET_PATH)
        except FileNotFoundError:
            pass

        logger.info("Access Gate Server Stopped")

        print("Access Gate Server stopped.")


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    app = AccessGateServer()

    try:

        app.start()

    except Exception as error:

        logger.exception("Server startup failed")

        print("Server Error:", error)