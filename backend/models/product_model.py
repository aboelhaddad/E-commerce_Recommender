from sqlalchemy import Column, Integer, String, Float
from database.connection_handler import Base


class Product (Base):
    __tablename__ = "products"

    id = Column(Integer , primary_key= True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(String(255))
    price = Column(Float, nullable=False)
    image_url = Column(String(255), nullable=True)
