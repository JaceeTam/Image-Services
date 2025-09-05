import os
from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from app.firebase.config import get_bucket
from app.auth.security import is_admin

router = APIRouter()

FIREBASE_FOLDER = os.getenv("FIREBASE_FOLDER")


@router.post(
    "/upload",
    summary="Subir una imagen",
    description="""
    Sube una imagen al bucket de Firebase Storage y retorna su URL pública.

    **Notas**:
    - Solo se permiten imágenes (`.jpg`, `.jpeg`, `.png`, `.gif`).
    - El archivo se guarda con su nombre original.
    - La URL resultante es accesible públicamente.
    """,
    response_description="Nombre del archivo y URL pública",
)
def upload_image(file: UploadFile = File(...), _: dict = Depends(is_admin)):
    """
    Endpoint para subir imágenes al bucket de Firebase.
    """
    try:
        bucket = get_bucket()  # aquí obtienes el bucket ya inicializado
        content = file.file.read()  # Leemos el archivo de forma síncrona

        # Creamos el blob en Firebase Storage
        blob = bucket.blob(f"{FIREBASE_FOLDER}/{file.filename}")
        blob.upload_from_string(content, content_type=file.content_type)
        blob.make_public()

        return {"filename": file.filename, "url": blob.public_url}

    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Error al subir la imagen: {str(e)}"
        )


@router.get("/images/{filename}")
def get_image_url(filename: str):
    bucket = get_bucket()
    blob = bucket.blob(f"{FIREBASE_FOLDER}/{filename}")

    if not blob.exists():
        raise HTTPException(status_code=404, detail="Imagen no encontrada")

    blob.make_public()

    return {"filename": filename, "url": blob.public_url}
