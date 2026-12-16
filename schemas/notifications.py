from pydantic import BaseModel, field_validator
from typing import Dict, Any, List, Optional, Union
from datetime import datetime
from enum import Enum


class NotifyModel(BaseModel):
    restaurant_id: int
    body: Dict[str, Any]


# class Location(BaseModel):
#     id: int
#     lat: str
#     long: str
#     address: Optional[str]
#     street: Optional[str]
#     name: Optional[str]
#     house: Optional[str]
#     apartment: Optional[str]
#     floor: Optional[str]
#     entrance: Optional[str]
#     comment: Optional[str]
#     comment: bool
#     user: int


class DiscountItems(BaseModel):
    id: int
    name: str
    photo: str
    quantity: int
    price: int
    originalPrice: int


class ContainerItem(BaseModel):
    id: int
    name: str
    size: str
    photo: str
    price: int
    quantity: int
    is_active: bool


class DiscountPercentInfo(BaseModel):
    id: int
    text: str
    type: str
    discount_sum: int | None = None
    discount_price: int | None = None
    discount_value: int | None = None


class ProductOption(BaseModel):
    id: int
    name: str
    price: int
    is_active: bool


class ProductItem(BaseModel):
    id: int | None = None
    name: str | None = None
    photo: str | None = None
    price: int | None = None
    discount: bool
    quantity: int | None = None
    container: bool | None = None
    options: ProductOption | None = None
    discount_info: Optional[DiscountPercentInfo] = None
    container_info: Optional[dict] = None


class Promo(BaseModel):
    code: str
    is_valid: bool
    status: str
    description: str
    start_date: str
    end_date: str


class Discount(BaseModel):
    discount: int
    type: str
    description: str
    final_total: int
    min_order_amount: int


class Promotion(BaseModel):
    promo: Promo
    discount: Discount


class PayloadModel(BaseModel):
    id: int
    created_by: str
    user_id: int
    orders_chat_id: str | None = None
    status: str
    # lat: Optional[str] = None
    # long: Optional[str] = None
    total_price: int
    updated_at: str
    restaurant: Dict[str, Any]
    products: List[ProductItem]
    created_at: str
    comment: str
    delivery_price: int
    user_phone_number: str
    location: Dict[str, Any]
    discount_items: List[DiscountItems]
    order_coast: str
    payment_type: str
    containers: List[ContainerItem]
    discount_info: Optional[Dict[str, Any]] = None
    # promotion: Promotion

    model_config = {
        "extra": "ignore",  # 🔥 убирает 422 из-за лишних полей Express
    }

    @field_validator("discount_info", mode="before")
    @classmethod
    def normalize_discount_info(cls, v):
        if not v:
            return None

        # percent discount — оставляем как есть
        if isinstance(v, dict) and v.get("type") == "percent_discount":
            return v

        # fallback (если вдруг будет другой формат)
        return v


class CourierModel(BaseModel):
    id: int
    username: str
    phone_number: str
    accepted_at: Optional[datetime] = None


class AcceptOrderModel(BaseModel):
    id: int
    orders_chat_id: str
    courier: CourierModel


class SupportModel(BaseModel):
    name: str
    email: Optional[str] = None
    phone: str
    subject: str
    message: str
    attachment: Optional[str] = None


class Code(BaseModel):
    text: str
    phone: str


class GrokSchema(BaseModel):
    name: str
    phone: str
    message: str
    chat_id: str


class ReviewType(str, Enum):
    VENDOR = "vendor"
    COURIER = "courier"


class ReviewSchema(BaseModel):
    created_by: Optional[int]
    orderId: Optional[int]
    userId: Optional[int]
    userName: Optional[str]
    type: ReviewType
    rating: Optional[int]

    tags: Optional[List[str]] = None
    comment: Optional[str] = None
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    courierName: str | None = None
    orderCreatedAt: datetime | None = None
    orderTotal: int | None = None
    vendor: str | None = None


class OFDSchema(BaseModel):
    error: str
    receipt: Optional[str]
    chat_id: Optional[int] = -5157406566


class CancelOrderDTO(BaseModel):
    order_id: int


class PaidOrderDTO(BaseModel):
    order_id: int


# {
#     "created_by": "Gulyamov Mirzogulyam",
#     "products": [
#         {
#             "id": 17,
#             "name": "Греческий",
#             "price": 25000,
#             "photo": "https://new.aurora-api.uz/media/Olivia/category/%D0%A1%D0%B0%D0%BB%D0%B0%D1%82%D1%8B/%D0%93%D1%80%D0%B5%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9.jpg",
#             "options": {
#                 "id": 89,
#                 "name": "1",
#                 "price": 45000,
#                 "is_active": true
#             },
#             "quantity": 1
#         },
#         {
#             "id": 297,
#             "photo": "https://new.aurora-api.uz/media/Olivia/category/%D0%A1%D0%B0%D0%BB%D0%B0%D1%82%D1%8B/%D0%BD%D0%BE%D0%B2%D1%8B%D0%B9_%D1%81%D0%B0%D0%BB%D0%B0%D1%82.jpeg",
#             "name": "новый салат",
#             "price": 230000,
#             "quantity": 1
#         }
#     ],
#     "total_price": 278500,
#     "lat": "39.74683768921751",
#     "long": "64.41118611988594",
#     "user_id": 2,
#     "user_phone_number": "+998934733223",
#     "orders_chat_id": -1002641409178,
#     "restaurant": {
#         "id": 3,
#         "name": "Olivia",
#         "address": "USA California",
#         "photo": "https://new.aurora-api.uz/media/Olivia/logo/0889x24izl.webp",
#         "phone": "+998881836222",
#         "lat": "39.769916",
#         "long": "64.4454786"
#     },
#     "location": {
#         "id": 150,
#         "lat": "39.74683768921751",
#         "long": "64.41118611988594",
#         "address": "улица Абдулазима Сами, 5Б микрорайон",
#         "street": null,
#         "name": "Дом",
#         "house": null,
#         "apartment": "1",
#         "floor": "3",
#         "entrance": "10",
#         "comment": "",
#         "is_active": true,
#         "user": 2
#     },
#     "status": "new",
#     "destination": {
#         "distance": "6.3 km",
#         "duration": "14 mins"
#     },
#     "delivery_price": 0,
#     "comment": "",
#     "courier": null,
#     "fee": 3500,
#     "id": 1578,
#     "created_at": "2025-08-19T04:32:56.226Z",
#     "updated_at": "2025-08-19T04:32:56.226Z"
# }
