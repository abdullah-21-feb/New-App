from typing import List, Tuple
from src.models import Suggestion, PriceHistory, Pro, Con, Source
from datetime import date


def get_suggestions(query: str) -> List[Suggestion]:
    """Simulates fetching autocomplete suggestions for a product query."""
    # In a real implementation, this would call an external API or a database.
    return [
        Suggestion(
            label="Samsung Galaxy S21 128GB",
            model="SM-G991B",
            confidence=0.9,
            tags=["samsung", "galaxy s21"],
            example_source="Amazon",
        ),
        Suggestion(
            label="Samsung Galaxy S21+ 128GB",
            model="SM-G996B",
            confidence=0.8,
            tags=["samsung", "galaxy s21 plus"],
            example_source="BestBuy",
        ),
        Suggestion(
            label="Samsung Galaxy S21 Ultra 128GB",
            model="SM-G998B",
            confidence=0.85,
            tags=["samsung", "galaxy s21 ultra"],
            example_source="Daraz",
        ),
    ]


def get_price_history(model: str) -> List[PriceHistory]:
    """Simulates fetching price history for a product model."""
    # This data is fabricated for demonstration purposes.
    return [
        PriceHistory(
            date=date(2023, 1, 15),
            price=799.99,
            currency="USD",
            source="Amazon",
            source_url="http://example.com/amazon/s21/2023-01",
            confidence=0.95,
            note="observed",
        ),
        PriceHistory(
            date=date(2023, 2, 15),
            price=789.99,
            currency="USD",
            source="Amazon",
            source_url="http://example.com/amazon/s21/2023-02",
            confidence=0.95,
            note="observed",
        ),
        # ... more data points could be added here
    ]


def get_reviews(model: str) -> Tuple[List[Pro], List[Con]]:
    """Simulates fetching and analyzing reviews to extract pros and cons."""
    pros = [
        Pro(
            point="Excellent camera quality",
            justification="Multiple reviews praise the camera's performance in various lighting conditions.",
            evidence_url="http://example.com/review1",
            confidence=0.88,
        ),
        Pro(
            point="Smooth 120Hz display",
            justification="The high refresh rate makes scrolling and animations feel very fluid.",
            evidence_url="http://example.com/review2",
            confidence=0.92,
        ),
    ]
    cons = [
        Con(
            point="No expandable storage",
            justification="The device does not have a microSD card slot, limiting storage options.",
            evidence_url="http://example.com/specsheet",
            confidence=0.99,
        ),
        Con(
            point="Battery life could be better",
            justification="Some users report that the battery does not last a full day with heavy use.",
            evidence_url="http://example.com/review3",
            confidence=0.75,
        ),
    ]
    return pros, cons


def get_sources(model: str) -> List[Source]:
    """Simulates fetching a list of data sources."""
    return [
        Source(
            name="Amazon",
            url="http://example.com/amazon",
            type="marketplace",
            retrieved_at=date(2024, 1, 20),
        ),
        Source(
            name="GSMArena",
            url="http://example.com/gsmarena_review",
            type="review",
            retrieved_at=date(2024, 1, 19),
        ),
    ]
