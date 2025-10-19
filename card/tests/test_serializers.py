"""
Unit tests for card serializers.
"""
import pytest
from card.serializers import CardSerializer


@pytest.mark.unit
class TestCardSerializer:
    """Test CardSerializer validation logic."""

    def test_valid_card_number(self, valid_visa_card):
        """Test serializer with valid card number."""
        serializer = CardSerializer(data={'number': valid_visa_card})
        assert serializer.is_valid()
        assert serializer.validated_data['number'] == valid_visa_card

    def test_invalid_card_number_luhn(self, invalid_card):
        """Test serializer rejects card failing Luhn check."""
        serializer = CardSerializer(data={'number': invalid_card})
        assert not serializer.is_valid()
        assert 'number' in serializer.errors
        assert 'Invalid card number' in str(serializer.errors['number'][0])

    def test_card_number_with_spaces(self):
        """Test serializer handles card numbers with spaces."""
        serializer = CardSerializer(data={'number': '4532 0151 1283 0366'})
        assert serializer.is_valid()
        # Spaces should be removed
        assert serializer.validated_data['number'] == '4532015112830366'

    def test_card_number_with_hyphens(self):
        """Test serializer handles card numbers with hyphens."""
        serializer = CardSerializer(data={'number': '4532-0151-1283-0366'})
        assert serializer.is_valid()
        # Hyphens should be removed
        assert serializer.validated_data['number'] == '4532015112830366'

    def test_card_number_with_mixed_separators(self):
        """Test serializer handles card numbers with mixed separators."""
        serializer = CardSerializer(data={'number': '4532 0151-1283 0366'})
        assert serializer.is_valid()
        assert serializer.validated_data['number'] == '4532015112830366'

    def test_missing_card_number(self):
        """Test serializer rejects missing card number."""
        serializer = CardSerializer(data={})
        assert not serializer.is_valid()
        assert 'number' in serializer.errors
        assert 'required' in str(serializer.errors['number'][0]).lower()

    def test_empty_card_number(self):
        """Test serializer rejects empty string."""
        serializer = CardSerializer(data={'number': ''})
        assert not serializer.is_valid()
        assert 'number' in serializer.errors

    def test_card_number_too_short(self):
        """Test serializer rejects card number that's too short."""
        serializer = CardSerializer(data={'number': '123456789'})
        assert not serializer.is_valid()
        assert 'number' in serializer.errors

    def test_card_number_too_long(self):
        """Test serializer rejects card number that's too long."""
        serializer = CardSerializer(data={'number': '12345678901234567890'})
        assert not serializer.is_valid()
        assert 'number' in serializer.errors

    def test_card_number_with_letters(self):
        """Test serializer rejects card number with letters."""
        serializer = CardSerializer(data={'number': '4532ABC123456789'})
        assert not serializer.is_valid()
        assert 'number' in serializer.errors
        assert 'must contain only digits' in str(serializer.errors['number'][0])

    def test_card_number_with_special_characters(self):
        """Test serializer rejects card number with special characters."""
        serializer = CardSerializer(data={'number': '4532*0151!1283@0366'})
        assert not serializer.is_valid()
        assert 'number' in serializer.errors
        assert 'must contain only digits' in str(serializer.errors['number'][0])

    @pytest.mark.parametrize("card_number", [
        "4532015112830366",    # Visa
        "5425233430109903",    # Mastercard
        "374245455400126",     # American Express
        "6011111111111117",    # Discover
    ])
    def test_multiple_valid_cards(self, card_number):
        """Test serializer with multiple valid card numbers."""
        serializer = CardSerializer(data={'number': card_number})
        assert serializer.is_valid()

    def test_none_card_number(self):
        """Test serializer rejects None as card number."""
        serializer = CardSerializer(data={'number': None})
        assert not serializer.is_valid()
        assert 'number' in serializer.errors
