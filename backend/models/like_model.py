from sqlalchemy import Column, Integer, String, ForeignKey
from database.connection_handler import Base
from sqlalchemy.orm import relationship


class Like(Base):
    __tablename__ = "likes"
    like_id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))

    user = relationship("User", backref="likes")
