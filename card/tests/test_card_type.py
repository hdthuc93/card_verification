"""
Unit tests for card type detection service.
"""
import pytest
from card.services import get_card_type


@pytest.mark.unit
class TestGetCardType:
    """Test card type detection logic."""

    @pytest.mark.parametrize("card_number,expected_type", [
        # Visa cards - start with 4, can be 13, 16, or 19 digits
        ("4532015112830366", "Visa"),           # 16 digits
        ("4111111111111", "Visa"),              # 13 digits
        ("4532015112830", "Visa"),              # 13 digits
        ("4532015112830366123", "Visa"),        # 19 digits
        ("4000000000000", "Visa"),              # 13 digits

        # Mastercard - starts with 51-55, must be 16 digits
        ("5425233430109903", "Mastercard"),     # Starts with 54
        ("5105105105105100", "Mastercard"),     # Starts with 51
        ("5205233430109903", "Mastercard"),     # Starts with 52
        ("5305233430109903", "Mastercard"),     # Starts with 53
        ("5505233430109903", "Mastercard"),     # Starts with 55

        # American Express - starts with 34 or 37, must be 15 digits
        ("374245455400126", "American Express"),    # Starts with 37
        ("340000000000009", "American Express"),    # Starts with 34
        ("371449635398431", "American Express"),    # Starts with 37

        # JCB - starts with 3528-3589, must be 16 digits
        ("3530111333300000", "JCB"),            # Starts with 3530
        ("3566002020360505", "JCB"),            # Starts with 3566
        ("3589123456789012", "JCB"),            # Starts with 3589

        # Unknown/Invalid combinations
        ("6011111111111117", "Unknown"),        # Discover (not supported)
        ("4532", "Unknown"),                    # Too short
        ("453201511283036612345", "Unknown"),   # Visa with wrong length (20 digits)
        ("5425233430109", "Unknown"),           # Mastercard too short
        ("54252334301099031", "Unknown"),       # Mastercard too long (17 digits)
        ("3742454554001", "Unknown"),           # Amex too short (13 digits)
        ("37424545540012612", "Unknown"),       # Amex too long (17 digits)
        ("3527111333300000", "Unknown"),        # JCB prefix too low (3527)
        ("3590111333300000", "Unknown"),        # JCB prefix too high (3590)
        ("1234567890123456", "Unknown"),        # Random number
        ("0000000000000000", "Unknown"),        # All zeros
        ("9999999999999999", "Unknown"),        # All nines
    ])
    def test_card_type_detection(self, card_number, expected_type):
        """Test card type detection with various card numbers."""
        assert get_card_type(card_number) == expected_type

    def test_visa_13_digits(self):
        """Test Visa detection with 13-digit card."""
        assert get_card_type("4111111111111") == "Visa"

    def test_visa_16_digits(self):
        """Test Visa detection with 16-digit card."""
        assert get_card_type("4532015112830366") == "Visa"

    def test_visa_19_digits(self):
        """Test Visa detection with 19-digit card."""
        assert get_card_type("4532015112830366123") == "Visa"

    def test_visa_wrong_length(self):
        """Test Visa with wrong length returns Unknown."""
        assert get_card_type("45320151128303") == "Unknown"  # 14 digits

    def test_mastercard_prefix_51(self):
        """Test Mastercard detection with prefix 51."""
        assert get_card_type("5105105105105100") == "Mastercard"

    def test_mastercard_prefix_55(self):
        """Test Mastercard detection with prefix 55."""
        assert get_card_type("5505233430109903") == "Mastercard"

    def test_mastercard_prefix_50_invalid(self):
        """Test that prefix 50 is not recognized as Mastercard."""
        assert get_card_type("5005233430109903") == "Unknown"

    def test_mastercard_prefix_56_invalid(self):
        """Test that prefix 56 is not recognized as Mastercard."""
        assert get_card_type("5605233430109903") == "Unknown"

    def test_mastercard_wrong_length(self):
        """Test Mastercard with wrong length returns Unknown."""
        assert get_card_type("542523343010990") == "Unknown"  # 15 digits

    def test_amex_prefix_34(self):
        """Test American Express detection with prefix 34."""
        assert get_card_type("340000000000009") == "American Express"

    def test_amex_prefix_37(self):
        """Test American Express detection with prefix 37."""
        assert get_card_type("374245455400126") == "American Express"

    def test_amex_wrong_length(self):
        """Test American Express with wrong length returns Unknown."""
        assert get_card_type("3742454554001269") == "Unknown"  # 16 digits

    def test_jcb_lower_bound(self):
        """Test JCB detection with lowest valid prefix (3528)."""
        assert get_card_type("3528111333300000") == "JCB"

    def test_jcb_upper_bound(self):
        """Test JCB detection with highest valid prefix (3589)."""
        assert get_card_type("3589111333300000") == "JCB"

    def test_jcb_below_lower_bound(self):
        """Test that prefix 3527 is not recognized as JCB."""
        assert get_card_type("3527111333300000") == "Unknown"

    def test_jcb_above_upper_bound(self):
        """Test that prefix 3590 is not recognized as JCB."""
        assert get_card_type("3590111333300000") == "Unknown"

    def test_jcb_wrong_length(self):
        """Test JCB with wrong length returns Unknown."""
        assert get_card_type("353011133330000") == "Unknown"  # 15 digits

    def test_empty_string(self):
        """Test that empty string raises appropriate error or returns Unknown."""
        # This will raise an error, which is expected behavior
        with pytest.raises((ValueError, IndexError)):
            get_card_type("")

    def test_single_digit(self):
        """Test single digit card number."""
        assert get_card_type("4") == "Unknown"

    def test_two_digits(self):
        """Test two digit card number."""
        assert get_card_type("45") == "Unknown"

    def test_three_digits(self):
        """Test three digit card number."""
        assert get_card_type("453") == "Unknown"

    def test_discover_not_supported(self):
        """Test that Discover cards return Unknown."""
        assert get_card_type("6011111111111117") == "Unknown"

    def test_returns_string(self):
        """Ensure get_card_type always returns a string."""
        result = get_card_type("4532015112830366")
        assert isinstance(result, str)

    def test_case_sensitivity_numbers(self):
        """Test that function works with numeric strings."""
        # All inputs should be numeric strings
        assert get_card_type("4532015112830366") == "Visa"
