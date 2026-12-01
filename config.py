import os

# ==========================================
# UNIX SOCKET ACCESS GATE
# PROJECT CONFIGURATION
# ==========================================

# Project information
APP_NAME = "UNIX Socket Access Gate"
APP_VERSION = "1.0.0"

# Socket configuration
SOCKET_PATH = "/tmp/unix_access_gate.sock"
BUFFER_SIZE = 4096

# Dashboard configuration
HOST = "127.0.0.1"
PORT = 5000
DEBUG = True

# Directory configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

LOG_DIR = os.path.join(BASE_DIR, "logs")
LOG_FILE = os.path.join(LOG_DIR, "access.log")

# Create log directory automatically
os.makedirs(LOG_DIR, exist_ok=True)

# Role-based permissions
ROLES = {
    "admin": [
        "read",
        "write",
        "delete",
        "view_logs"
    ],

    "user": [
        "read",
        "write"
    ],

    "guest": [
        "read"
    ]
}

# Security configuration
ALLOWED_UIDS = { os.getuid():"admin"
}

# Access control messages
ACCESS_GRANTED = "Access Granted"
ACCESS_DENIED = "Access Denied"

# Logging configuration
LOG_FORMAT = "%(asctime)s | %(levelname)s | %(message)s"
LOG_LEVEL = "INFO"