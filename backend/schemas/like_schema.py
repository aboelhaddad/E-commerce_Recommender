from pydantic import BaseModel

class LikeRequest(BaseModel):
    product_id: int



class LikeResponse(BaseModel):
    like_id: int
    product_id: int
    username: str

    class Config:
        orm_mode = True
