from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from enum import Enum


class ProductStatus(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    DRAFT = "DRAFT"


class Product(BaseModel):
    id: str
    name: str
    slug: str
    description: str
    price: float
    discountPrice: Optional[float] = None
    sku: str
    stockQuantity: int
    isInStock: bool
    categoryId: str
    brandId: Optional[str] = None
    images: List[str]
    status: ProductStatus = ProductStatus.ACTIVE
    createdAt: datetime
    updatedAt: datetime