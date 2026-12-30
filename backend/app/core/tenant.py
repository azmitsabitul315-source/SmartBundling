from dataclasses import dataclass

from fastapi import Header, HTTPException, status

from app.core.config import get_settings


@dataclass(frozen=True)
class TenantContext:
    """Server-side authenticated tenant and actor identity."""

    business_id: str
    user_id: str


def get_current_tenant(
    x_business_id: str | None = Header(default=None, alias="X-Business-Id"),
    x_user_id: str | None = Header(default=None, alias="X-User-Id"),
) -> TenantContext:
    """Resolve the active tenant server-side.

    Single swap point for team integration: when the shared JWT/session auth
    module is merged into main, replace this implementation to extract
    `business_id` and `user_id` from the verified token/session.
    Never read `business_id` from a request body.
    """
    settings = get_settings()
    if settings.auth_mode != "dev_header":
        raise HTTPException(
            status_code=status.HTTP_501_NOT_IMPLEMENTED,
            detail="Configured auth_mode is not yet wired to shared auth.",
        )

    if not x_business_id or not x_business_id.strip():
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required: missing X-Business-Id tenant context.",
        )

    business_id = x_business_id.strip()
    user_id = x_user_id.strip() if x_user_id and x_user_id.strip() else "dev-user"
    return TenantContext(business_id=business_id, user_id=user_id)
