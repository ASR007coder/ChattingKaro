# # chattingKaro/backend/schemas/session.py

from typing import Annotated, Literal

from pydantic import BaseModel, StringConstraints, StrictBool



class VisitorSessionRequest(BaseModel):
    gender: Literal["male", "female"]

    is_adult: StrictBool

    captcha_token: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True,
            min_length=1,
            max_length=4096
        )
    ]