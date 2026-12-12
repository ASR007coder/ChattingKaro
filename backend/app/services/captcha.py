# chattingKaro/backend/app/services/captcha.py
import httpx

from backend.core.config import setting


CLOUDFLARE_VERIFY_URL = (
    "https://challenges.cloudflare.com/turnstile/v0/siteverify"
)


async def verify_captcha(token: str) -> bool:
    payload = {
        "secret": setting.TURNSTILE_SECRET_KEY,
        "response": token,
    }

    async with httpx.AsyncClient(timeout=5.0) as client:
        response = await client.post(
            CLOUDFLARE_VERIFY_URL,
            data=payload,
        )

        response.raise_for_status()

        result = response.json()

        return result.get("success", False) is True
