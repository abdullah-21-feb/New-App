from typing import List
from datetime import date
from src.models import (
    PriceHistory,
    GraphMetadata,
    Pro,
    Con,
    Recommendation,
    Alternative,
    Suggestion,
    SelectedProduct,
)


def process_selected_product(selected: Suggestion) -> SelectedProduct:
    """Processes a selected suggestion into a standard product format."""
    return SelectedProduct(
        title=selected.label,
        model=selected.model,
        normalized_model=selected.label.lower().replace(" ", "-"),
        confirmed_by="user_selection_simulation",
    )


def generate_graph_metadata(price_history: List[PriceHistory]) -> GraphMetadata:
    """Generates graph metadata based on the available price history."""
    if not price_history:
        today = date.today()
        return GraphMetadata(
            date_from=today,
            date_to=today,
            granularity="monthly",
            currency="USD",
            missing_data_handling="no_data",
        )

    # In a real scenario, we would check all dates. For this simulation, we assume it's sorted.
    date_from = price_history[0].date
    date_to = price_history[-1].date
    currency = price_history[0].currency if price_history else "USD"

    return GraphMetadata(
        date_from=date_from,
        date_to=date_to,
        granularity="monthly",
        currency=currency,
        missing_data_handling="interpolation_simulation",
    )


def formulate_recommendation(pros: List[Pro], cons: List[Con]) -> Recommendation:
    """Formulates a buying recommendation based on pros and cons."""
    # Simple logic: if more pros than cons and high confidence, recommend.
    # This is a placeholder for a more sophisticated recommendation engine.
    if len(pros) > len(cons):
        buy_now = "consider"
        reason = "The product has more pros than cons and is generally well-regarded. However, newer models may be available."
    else:
        buy_now = "no"
        reason = "The product has a significant number of cons or better alternatives are available."

    alternatives = [
        Alternative(title="Google Pixel 6", why="Comparable camera, often cheaper."),
        Alternative(
            title="Samsung Galaxy S22",
            why="Newer model with longer software support.",
        ),
    ]

    return Recommendation(buy_now=buy_now, reason=reason, alternatives=alternatives)


def generate_bangla_summary(result: "ProductResearchResult") -> str:
    """Generates a human-readable summary in Bangla based on the research result."""
    # This is a template-based summary. A more advanced version could use NLP.
    product_title = result.selected_product.title

    buy_now_map = {
        "yes": "একটি চমৎকার সিদ্ধান্ত",
        "no": "না কেনার পরামর্শ দেওয়া হচ্ছে",
        "consider": "বিবেচনা করা যেতে পারে",
    }
    recommendation_text = buy_now_map.get(result.recommendation.buy_now, "সিদ্ধান্ত নেওয়া কঠিন")

    summary = f"### {product_title} কেনার সারসংক্ষেপ\n\n"
    summary += f"**সুপারিশ:** আমাদের বিশ্লেষণ অনুযায়ী, এই মুহূর্তে এই পণ্যটি কেনা **{recommendation_text}**।\n"
    summary += f"**কারণ:** {result.recommendation.reason}\n\n"

    if result.pros:
        summary += "**প্রধান সুবিধা:**\n"
        for pro in result.pros[:2]:  # Show top 2 pros
            summary += f"- {pro.point}\n"

    if result.cons:
        summary += "\n**প্রধান অসুবিধা:**\n"
        for con in result.cons[:2]:  # Show top 2 cons
            summary += f"- {con.point}\n"

    if result.recommendation.alternatives:
        summary += "\n**বিকল্প পণ্য:**\n"
        for alt in result.recommendation.alternatives:
            summary += f"- **{alt.title}**: {alt.why}\n"

    summary += "\n*এই সারসংক্ষেপটি স্বয়ংক্রিয়ভাবে তৈরি এবং শুধুমাত্র তথ্যের জন্য 제공 করা হয়েছে।*"

    return summary.strip()
