from fastapi import APIRouter, HTTPException
from app.firebase import firestore_db
from app.schemas.user import UserCreate, UserUpdate

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/{user_id}")
def get_user(user_id: str):
    doc = firestore_db.collection("users").document(user_id).get()
    if not doc.exists:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return {"id": doc.id, **doc.to_dict()}


@router.get("/")
def list_users():
    docs = firestore_db.collection("users").stream()
    return [{"id": doc.id, **doc.to_dict()} for doc in docs]


@router.delete("/{user_id}")
def delete_user(user_id: str):
    doc_ref = firestore_db.collection("users").document(user_id)
    doc = doc_ref.get()
    if not doc.exists:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    doc_ref.delete()
    return {"message": "Usuario eliminado correctamente", "id": user_id}


@router.put("/{user_id}")
def update_user(user_id: str, user: UserUpdate):
    data = user.model_dump(exclude_unset=True)
    if not data:
        raise HTTPException(status_code=400, detail="No hay datos para actualizar")
    doc_ref = firestore_db.collection("users").document(user_id)
    doc = doc_ref.get()
    if not doc.exists:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    doc_ref.update(data)
    return {"id": user_id, **data}


@router.post("/")
def create_user(user: UserCreate):
    doc_ref = firestore_db.collection("users").document()
    doc_ref.set(user.model_dump())
    return {"id": doc_ref.id, **user.model_dump()}
