from pydantic import BaseModel, Field, ConfigDict, field_validator
from typing import Optional, Literal


class MenuItemCreate(BaseModel):
    dish_code: str
    dish_name: str = Field(..., min_length=1)
    calorie_count: int = Field(..., gt=0)
    price: float = Field(..., gt=0)
    status: Literal["AVAILABLE", "OUT_OF_STOCK"] = "AVAILABLE"


class MenuItemUpdate(BaseModel):
    dish_code: Optional[str] = None
    dish_name: Optional[str] = None
    calorie_count: Optional[int] = Field(None, gt=0)
    price: Optional[float] = Field(None, gt=0)
    status: Optional[Literal["AVAILABLE", "OUT_OF_STOCK"]] = None

    @field_validator("dish_name")
    @classmethod
    def validate_name(cls, value):
        if value is not None and value.strip() == "":
            raise ValueError("dish_name không được để trống")
        return value


class MenuItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    dish_code: str
    dish_name: str
    calorie_count: int
    price: float
    status: str