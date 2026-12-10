from about_ankush.app.shared.settings import settings

def _normalize_prefix(val: str | None, default: str) -> str:
    """Ensure a URL path prefix starts with '/' and has no trailing '/'
    (excep when it's exactly '/')."""
    raw = (val or default).strip()
    if not raw:
        raw = default
    if not raw.startswith("/"):
        raw = f"/{raw}"
    # Avoid turning '/' into '/'
    raw = raw.rstrip('/') or "/"
    return raw

class Config:
    class FastAPI:
        API_VERSION_PREFIX = _normalize_prefix(
            settings.api_prefix_url, "amplify/ng/eval/api/v1"
        )
        STATUS_ROUTE = f"{API_VERSION_PREFIX}/status"
        HEALTH_IS_ALIVE_ROUTE= f"{API_VERSION_PREFIX}/health/is-alive"
        HEALTH_IS_READY_ROUTE= f"{API_VERSION_PREFIX}/health/is-ready"
        INFO_ROUTE = f"{API_VERSION_PREFIX}/api/info"
        DOCS_URL= f"{API_VERSION_PREFIX}/docs"
        OPENAPI_URL= f"{API_VERSION_PREFIX}/openapi.json"


