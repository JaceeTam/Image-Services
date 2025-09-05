"""Verificación de token"""

from fastapi import HTTPException, status, Header
from app.firebase.config import verify_firebase_token


def verify_token(authorization: str = Header(...)):
    """Extrae y valida un token Bearer de Firebase."""
    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Formato inválido. Esperado 'Bearer <token>'",
        )
    token = authorization.replace("Bearer ", "").strip()

    try:
        email = verify_firebase_token(token)
        if not email:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token válido pero sin email asociado",
            )
        return email
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Token inválido o expirado"
        )
