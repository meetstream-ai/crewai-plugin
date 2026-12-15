import uvicorn

from crewai_plugin.privacy import disable_reporting


def main() -> None:
    disable_reporting()
    from crewai_plugin.server import Settings, create_app

    try:
        settings = Settings.from_env()
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc
    uvicorn.run(create_app(settings), host=settings.host, port=settings.port)


if __name__ == "__main__":
    main()
