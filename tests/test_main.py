import pytest
from fastapi.testclient import TestClient
from src.main import app
from src.models import FullResponse, ProductResearchResult

client = TestClient(app)


def test_research_endpoint_success():
    # Arrange
    query = {"query": "Samsung Galaxy S21"}

    # Act
    response = client.post("/research", json=query)

    # Assert
    assert response.status_code == 200

    # Validate the overall response structure
    response_json = response.json()
    assert "bangla_summary" in response_json
    assert "product_data" in response_json

    # Validate the Bangla summary is a non-empty string
    assert isinstance(response_json["bangla_summary"], str)
    assert len(response_json["bangla_summary"]) > 0

    # Validate the structured data against the Pydantic models
    try:
        # This will raise a validation error if the structure is wrong
        product_data = ProductResearchResult(**response_json["product_data"])
    except Exception as e:
        pytest.fail(f"Product data failed Pydantic validation: {e}")

    # A few specific checks on the content
    assert product_data.selected_product.model == "SM-G991B"
    assert len(product_data.suggestions) > 0
    assert len(product_data.price_history) > 0


def test_research_endpoint_empty_query():
    # It's good practice to test edge cases, though the current implementation
    # doesn't handle this differently.
    # Arrange
    query = {"query": ""}

    # Act
    response = client.post("/research", json=query)

    # Assert
    assert response.status_code == 200
    response_data = FullResponse(**response.json())
    assert response_data.product_data.selected_product.model == "SM-G991B"
