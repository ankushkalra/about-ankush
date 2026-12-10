from about_ankush.app.main.config import Config
from about_ankush.app.services.auth_service import AuthService

class AuthMiddleware:
    def __init__(self):
        self.auth_service = AuthService()
        self.excluded_paths = [
            Config.FastAPI.STATUS_ROUTE,
            Config.FastAPI.HEALTH_IS_ALIVE_ROUTE,
            Config.FastAPI.HEALTH_IS_READY_ROUTE,
            Config.FastAPI.INFO_ROUTE,
            Config.FastAPI.DOCS_URL,
            Config.FastAPI.OPENAPI_URL,
        ]

    # Add the filter only once


