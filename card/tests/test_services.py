"""
Unit tests for card services (business logic).
"""
import pytest
from card.services import check_luhn


@pytest.mark.unit
class TestCheckLuhn:
    """Test the Luhn algorithm implementation."""

    @pytest.mark.parametrize("card_number,expected", [
        # Valid cards
        ("4532015112830366", True),   # Visa
        ("5425233430109903", True),   # Mastercard
        ("374245455400126", True),    # American Express
        ("6011111111111117", True),   # Discover
        ("3530111333300000", True),   # JCB
        ("0000000000000000", True),  # All zeros
        # Invalid cards
        ("1234567890123456", False),  # Random invalid
        ("4532015112830367", False),  # Last digit changed
        ("5425233430109904", False),  # Last digit changed
        ("1111111111111111", False),  # All ones
    ])
    def test_luhn_algorithm(self, card_number, expected):
        """Test Luhn algorithm with various valid and invalid card numbers."""
        assert check_luhn(card_number) == expected

    def test_luhn_returns_boolean(self):
        """Ensure check_luhn always returns boolean."""
        result = check_luhn("4532015112830366")
        assert isinstance(result, bool)
        assert result is True
