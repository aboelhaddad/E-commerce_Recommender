import os
import re
import json
from google import generativeai as genai
from sqlalchemy.orm import Session
from models.product_model import Product


GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)
MODEL_NAME = "gemini-2.5-flash"



def generate_prompt(liked_products: list[Product], all_products: list[Product]) -> str:


    liked_text = "\n".join(f"- {p.id}: {p.title}" for p in liked_products)
    catalog_text = "\n".join(f"- {p.id}: {p.title}" for p in all_products)

    prompt = f"""
    You are an AI product recommender for an e-commerce website.

    The user liked the following products:
    {liked_text or "None"}

    Here is our full product catalog:
    {catalog_text}

    Please select up to 3 items *from the catalog only* that this user will most likely like,
    but do NOT include already liked products.

    Return your answer strictly as a valid JSON array like this:
    [
      {{"id": 1, "title": "Product Name"}},
      {{"id": 2, "title": "Another Product"}}
    ]

    Do not include text, explanations, or markdown — only valid JSON.
    """
    return prompt.strip()



def get_recommendations_from_gemini(db: Session, liked_products: list[Product]):

    all_products = db.query(Product).all()
    prompt = generate_prompt(liked_products, all_products)

    model = genai.GenerativeModel(MODEL_NAME)
    response = model.generate_content(prompt)
    text = response.text.strip()

    try:
        match = re.search(r"\[.*\]", text, re.DOTALL)
        if match:
            data = json.loads(match.group(0))
        else:
            data = []
    except Exception as e:
        data = []

    valid_ids = [rec.get("id") for rec in data if isinstance(rec.get("id"), int)]
    products = []
    if valid_ids:
        db_products = db.query(Product).filter(Product.id.in_(valid_ids)).all()
        products = [
            {
                "id": p.id,
                "title": p.title,
                "price": p.price,
                "description": p.description,
                "image_url": p.image_url,
            }
            for p in db_products
        ]

    if not products:
        products = [
            {
                "id": p.id,
                "title": p.title,
                "price": p.price,
                "description": p.description,
                "image_url": p.image_url,
            }
            for p in all_products[:5]
        ]

    return products
