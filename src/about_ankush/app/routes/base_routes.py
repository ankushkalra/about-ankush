from abc import ABC, abstractmethod

from fastapi import APIRouter
from about_ankush.app.main.auth_middleware import AuthMiddleware
from logging import Logger

class BaseRoutes(ABC):
    """
    Base class for all API route handlers.
    """

    def __init__(self):
        """
        Initialize the base routes with mandatory logger.

        Args:
            logger (Logger): The logger instance to use for all routes

        Raises:
            ValueError: if logger is None
        """

        # Initialize the auth middleware with the same logger
        self.auth_middleware = AuthMiddleware()

        # self.require_roles = self.auth_middleware.require_roles
        # self.get_current_user = self.auth_middleware.get_current_user

    def get_router(self) -> APIRouter:
        router = APIRouter()

        return router


