"""
Pytest configuration and fixtures for card app tests.
"""
import pytest
from rest_framework.test import APIClient


@pytest.fixture
def api_client():
    """Fixture to provide DRF API client."""
    return APIClient()


@pytest.fixture
def valid_visa_card():
    """Fixture providing valid Visa card number."""
    return "4532015112830366"


@pytest.fixture
def valid_mastercard():
    """Fixture providing valid Mastercard number."""
    return "5425233430109903"


@pytest.fixture
def valid_amex():
    """Fixture providing valid American Express number."""
    return "374245455400126"


@pytest.fixture
def valid_jcb():
    """Fixture providing valid JCB card number."""
    return "3530111333300000"


@pytest.fixture
def valid_discover():
    """Fixture providing valid Discover card number (Unknown type in our system)."""
    return "6011111111111117"


@pytest.fixture
def invalid_card():
    """Fixture providing invalid card number (fails Luhn check)."""
    return "1234567890123456"
