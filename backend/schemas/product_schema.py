# backend/schemas/product_schema.py
from pydantic import BaseModel, Field
from typing import Optional

class ProductSchema(BaseModel):
   
    id: int = Field(..., description="Unique product ID")
    title: str = Field(..., description="Product title")
    description: Optional[str] = Field(None, description="Short description of the product")
    price: float = Field(..., gt=0, description="Product price must be > 0")
    image_url: Optional[str] = Field(None, description="Image link")