from pydantic import BaseModel
from typing import List

class OfferItem(BaseModel):
    item_name: str
    quantity: int
    offered_price_per_unit: float

class NegotiationResponse(BaseModel):
    message: str
    offers: List[OfferItem]
    accept: bool