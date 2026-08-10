from pydantic import BaseModel, Field

class APIResponse(BaseModel):
    name: str = Field(min_length=2, max_length=100)

class DishUpdate(APIResponse):
    price: float = Field(min_length=1 ,gt=0)
    category_id: int = Field(min_length=1)