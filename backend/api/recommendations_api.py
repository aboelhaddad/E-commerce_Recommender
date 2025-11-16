from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.connection_handler import get_db
from models.like_model import Like
from models.product_model import Product
from core.dependencies import get_current_user
from services.gemini_service import get_recommendations_from_gemini

router = APIRouter(prefix="/api/recommendations", tags=["Recommendations"])


@router.get("/")
def get_recommendations(db: Session = Depends(get_db), user=Depends(get_current_user)):

    liked_products = (
        db.query(Product)
        .join(Like, Like.product_id == Product.id)
        .filter(Like.user_id == user.id)
        .all()
    )


    if not liked_products:
        all_products = db.query(Product).limit(3).all()
        return {
            "user_id": user.id,
            "source": "default",
            "recommendations": [
                {
                    "id": p.id,
                    "title": p.title,
                    "price": p.price,
                    "description": p.description,
                    "image_url": p.image_url,
                }
                for p in all_products
            ],
        }

    ai_recommendations = get_recommendations_from_gemini(db, liked_products)

    return {
        "user_id": user.id,
        "source": "Gemini",
        "recommendations": ai_recommendations,
    }
