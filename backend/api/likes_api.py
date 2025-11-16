from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.connection_handler import get_db
from models.like_model import Like
from schemas.like_schema import LikeRequest
from core.dependencies import get_current_user

router = APIRouter(prefix="/api/likes", tags=["Likes"])

@router.post("/")
def toggle_like(
    request: LikeRequest,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    """Add or remove like for a product based on current state."""

    like = db.query(Like).filter_by(product_id=request.product_id, user_id=user.id).first()

    if like:
        db.delete(like)
        db.commit()
        return {"message": "Like removed"}

    new_like = Like(product_id=request.product_id, user_id=user.id)
    db.add(new_like)
    db.commit()
    return {"message": "Product liked"}

@router.get("/")
def get_user_likes(
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    """Get all liked products for the current user."""
    username = user.username
    return db.query(Like).filter_by(user_id=user.id).all()
