from typing import Annotated

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login", auto_error=False)


def get_optional_token(token: Annotated[str | None, Depends(oauth2_scheme)]) -> str | None:
    return token

