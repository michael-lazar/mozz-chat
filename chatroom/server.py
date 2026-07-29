from jetforce import GeminiServer

from chatroom import settings
from chatroom.app import app


def main() -> None:
    server = GeminiServer(
        app,
        host=settings.HOST,
        port=settings.PORT,
        hostname=settings.HOSTNAME,
        certfile=settings.CERTFILE,
        keyfile=settings.KEYFILE,
        proxy_protocol=settings.PROXY_PROTOCOL,
    )
    server.run()


if __name__ == "__main__":
    main()
