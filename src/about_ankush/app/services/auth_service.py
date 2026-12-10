import base64
from fastapi import HTTPException, Response, status
from pydantic_core.core_schema import is_instance_schema

import jwt
from about_ankush.app.shared.settings import settings

class AuthService:
    """Service for handling authentication-related operations, including JWT renewal."""

    def validate_token(self, token: str):
        try:
            algorithm = "RS256"

            public_key = settings.irpm_public_key
            issuer = settings.irpm_issuer,
            audience = settings.irpm_audience

            if public_key is None or issuer is None or audience is None:
                print("Public key, issuer or audience environment variable(s) not set")
                raise ValueError("Public key, issuer or audience environment variable(s) not set")

            decode_options = {
                "verify_signature": True,
                "verify_aud": True,
                "verify_iss": True,
                "verify_exp": True,
                "verify_crit": True,
            }

            payload = jwt.decode(
                token,
                public_key,
                algorithms=[algorithm],
                audience=audience,
                issuer=issuer,
                options=decode_options, # type: ignore[arg-type]
            )

            return payload
        except jwt.PyJWTError as e:
            print(f"Token invalid: {e}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token",
                headers={"WWW-Authenticate": "Bearer"}
            )

    def set_cookies(self, response: Response, jwt_token: str, payload: dict):
        response.set_cookie(
            key="user-auth",
            value=jwt_token,
            httponly=True,
            secure=True,
            samesite="lax",
            max_age=86400
        )

        try:
            usr = payload.get("usr", {})
            roles = usr.get("role", [])

            # Flatten roles if it's a dictionary (resource-based access)
            user_roles = []
            if isinstance(roles, list):
                user_roles = roles
            elif isinstance(roles, dict):
                for r_list in roles.values():
                    if isinstance(r_list, list):
                        user_roles.extend(r_list)

            # Deduplicate
            user_roles = list(set(user_roles))

            # Build simple pipe-delimited format (WAF-friendly, no JSON special chars)
            user_id = str(usr.get("id", ""))
            user_name = usr.get("name", "")
            if isinstance(user_name, list):
                user_name = " ".join(str(n) for n in user_name)
            else:
                user_name = str(user_name)

            roles_str = ",".join(user_roles)
            exp_time = str(payload.get("exp", ""))

            # Format: id|name|role1,role2,role3|expiredTime
            user_info_str = f"{user_id}|{user_name}|{roles_str}|{exp_time}"

            # Encode as URL-safe Base64, strip padding
            b64_str = (
                base64.urlsafe_b64encode(user_info_str.encode()).decode().rstrip("=")
            )

            response.set_cookie(
                key="user-info",
                value=b64_str,
                # httponly is intentionally False: this cookie contains only non-sensitive
                # display metadata (user ID, display name, role list, token expiry).
                # It carriers no credentials or session tokens - those are held exclusively
                # js-cookie to personalize the UI without an extra API round-trip.
                # Risk accepted: an XSS attacker could read name/roles, but cannot use this
                # cookie to authenticate. Reviewed and accepted as low-risk.
                httponly=False,
                secure=True,
                samesite="lax",
                max_age=86400
            )
        except Exception as e:
            print(f"Failed to set user_info cookie: {e}")




