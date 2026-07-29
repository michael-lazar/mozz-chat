# mozz-chat

The code powering [gemini://chat.mozz.us](https://portal.mozz.us/gemini/chat.mozz.us/)

This app was written as an example of an async application for the
[jetforce](https://github.com/michael-lazar/jetforce/blob/master/examples/chatroom.py) server
framework. It was originally embedded in my mozz.us server, but has since been moved to this
standalone public repo to make it easier to manage and deploy.

## Development

```bash
# Download the source
git clone https://github.com/michael-lazar/mozz-chat
cd mozz-chat/

# Initialize a virtual environment and install dependencies, etc.
# (requires uv, https://docs.astral.sh/uv/)
tools/bootstrap

# Initialize pre-commit hooks
uv run pre-commit install

# Launch the dev server
tools/start

# Run the tests, linters, etc.
tools/pytest
tools/mypy
tools/ruff check
```

## Settings

All settings are read from environment variables at startup.

| Variable         | Default                 | Description                                         |
|------------------|-------------------------|-----------------------------------------------------|
| `HOST`           | `127.0.0.1`             | Address to bind to                                  |
| `PORT`           | `1965`                  | Port to bind to                                     |
| `HOSTNAME`       | `localhost`             | Hostname used for request routing                   |
| `CERTFILE`       | (ad-hoc cert)           | Path to the TLS certificate chain                   |
| `KEYFILE`        | (ad-hoc cert)           | Path to the TLS private key                         |
| `PROXY_PROTOCOL` | `false`                 | Accept the HAProxy PROXY protocol header (v1 or v2) |
| `HISTORY_FILE`   | `data/chat_history.txt` | Plain text file where all messages are persisted    |
