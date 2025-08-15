from pydantic import BaseModel, Field
from typing import List, Optional, Literal
from datetime import date, datetime


class Suggestion(BaseModel):
    label: str
    model: str
    confidence: float
    tags: List[str]
    example_source: str


class SelectedProduct(BaseModel):
    title: str
    model: str
    normalized_model: str
    confirmed_by: Optional[str]


class PriceHistory(BaseModel):
    date: date
    price: float
    currency: str
    source: str
    source_url: str
    confidence: float
    note: Literal["observed", "interpolated", "estimated"]


class GraphMetadata(BaseModel):
    date_from: date
    date_to: date
    granularity: Literal["monthly", "quarterly", "yearly"]
    currency: str
    missing_data_handling: str


class Pro(BaseModel):
    point: str
    justification: str
    evidence_url: Optional[str]
    confidence: float


class Con(BaseModel):
    point: str
    justification: str
    evidence_url: Optional[str]
    confidence: float


class Alternative(BaseModel):
    title: str
    why: str


class Recommendation(BaseModel):
    buy_now: Literal["yes", "no", "consider"]
    reason: str
    alternatives: List[Alternative]


class Source(BaseModel):
    name: str
    url: str
    type: Literal["marketplace", "review", "spec", "other"]
    retrieved_at: date


class ProductResearchResult(BaseModel):
    suggestions: List[Suggestion]
    selected_product: SelectedProduct
    price_history: List[PriceHistory]
    graph_metadata: GraphMetadata
    pros: List[Pro]
    cons: List[Con]
    recommendation: Recommendation
    sources: List[Source]
    generated_at: datetime
    data_limitations: Optional[str] = Field(None, description="Describes gaps if price history < 12 months")


class FullResponse(BaseModel):
    """The full response including the Bangla summary and the structured product data."""
    bangla_summary: str
    product_data: ProductResearchResult
