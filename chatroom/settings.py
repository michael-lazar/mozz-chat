"""
Server settings, all controllable via environment variables.
"""

import os


def get_bool(name: str, default: bool = False) -> bool:
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() in ("1", "true", "yes", "on")


HOST = os.environ.get("HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", "1965"))
HOSTNAME = os.environ.get("HOSTNAME", "localhost")

# TLS server certificate; jetforce will generate an ad-hoc self-signed
# certificate for development when unset.
CERTFILE = os.environ.get("CERTFILE")
KEYFILE = os.environ.get("KEYFILE")

# Accept the HAProxy PROXY protocol header on incoming connections to
# recover the client IP when running behind a reverse proxy.
PROXY_PROTOCOL = get_bool("PROXY_PROTOCOL")

# All messages are persisted to this plain text file.
HISTORY_FILE = os.environ.get("HISTORY_FILE", "data/chat_history.txt")
