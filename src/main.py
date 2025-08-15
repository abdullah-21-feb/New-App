from fastapi import FastAPI, Body
from src.models import ProductResearchResult, FullResponse
from src.data_sources import get_suggestions, get_price_history, get_reviews, get_sources
from src.logic import (
    process_selected_product,
    generate_graph_metadata,
    formulate_recommendation,
    generate_bangla_summary,
)
from datetime import datetime, timezone

app = FastAPI()


@app.post("/research", response_model=FullResponse)
def research_product(query: str = Body(..., embed=True)):
    # Step 1: Get suggestions for the query
    suggestions = get_suggestions(query)
    if not suggestions:
        # Handle case where no suggestions are found
        # This part can be improved with proper error handling
        return {"error": "No products found for the given query"}

    # Step 2: Simulate user selecting the first suggestion
    selected_suggestion = suggestions[0]
    selected_product = process_selected_product(selected_suggestion)

    # Step 3: Fetch all data for the selected product
    price_history = get_price_history(selected_product.model)
    pros, cons = get_reviews(selected_product.model)
    sources = get_sources(selected_product.model)

    # Step 4: Apply business logic to process the data
    graph_metadata = generate_graph_metadata(price_history)
    recommendation = formulate_recommendation(pros, cons)

    # Step 5: Check for data limitations
    data_limitations = None
    if len(price_history) < 12:
        data_limitations = "Data for a full 12-month period is not available, which may affect trend analysis."

    # Step 6: Assemble the structured data payload
    product_data = ProductResearchResult(
        suggestions=suggestions,
        selected_product=selected_product,
        price_history=price_history,
        graph_metadata=graph_metadata,
        pros=pros,
        cons=cons,
        recommendation=recommendation,
        sources=sources,
        generated_at=datetime.now(timezone.utc),
        data_limitations=data_limitations,
    )

    # Step 7: Generate the Bangla summary
    summary = generate_bangla_summary(product_data)

    # Step 8: Assemble the final response
    return FullResponse(bangla_summary=summary, product_data=product_data)
