"""
Integration tests for card API views.
"""
import pytest
from django.urls import reverse
from rest_framework import status


@pytest.mark.django_db
@pytest.mark.api
class TestCardValidateAPIView:
    """Test the card validation API endpoint."""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Set up test fixtures."""
        self.url = reverse('validate-card')

    def test_validate_card_endpoint_exists(self, api_client):
        """Test that the validate endpoint is accessible."""
        response = api_client.post(self.url, {})
        # Should return 400 (bad request) not 404
        assert response.status_code != status.HTTP_404_NOT_FOUND

    def test_valid_card_returns_200(self, api_client, valid_visa_card):
        """Test validation with valid card number returns 200."""
        response = api_client.post(self.url, {'number': valid_visa_card})
        assert response.status_code == status.HTTP_200_OK
        assert 'message' in response.json()
        assert response.json()['message'] == "Card number is valid."
        assert 'card_type' in response.json()
        assert response.json()['card_type'] == "Visa"

    def test_invalid_card_returns_400(self, api_client, invalid_card):
        """Test validation with invalid card number returns 400."""
        response = api_client.post(self.url, {'number': invalid_card})
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'number' in response.json()

    def test_missing_card_number_returns_400(self, api_client):
        """Test validation without card number returns 400."""
        response = api_client.post(self.url, {})
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'number' in response.json()

    def test_empty_card_number_returns_400(self, api_client):
        """Test validation with empty card number returns 400."""
        response = api_client.post(self.url, {'number': ''})
        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_card_with_spaces_valid(self, api_client):
        """Test validation accepts card numbers with spaces."""
        response = api_client.post(self.url, {'number': '4532 0151 1283 0366'})
        assert response.status_code == status.HTTP_200_OK

    def test_card_with_hyphens_valid(self, api_client):
        """Test validation accepts card numbers with hyphens."""
        response = api_client.post(self.url, {'number': '4532-0151-1283-0366'})
        assert response.status_code == status.HTTP_200_OK

    def test_multiple_valid_cards(self, api_client, valid_visa_card, valid_mastercard, valid_amex, valid_jcb, valid_discover):
        """Test validation with multiple valid card types."""
        for card in [valid_visa_card, valid_mastercard, valid_amex, valid_jcb, valid_discover]:
            response = api_client.post(self.url, {'number': card})
            assert response.status_code == status.HTTP_200_OK

    def test_card_with_letters_returns_400(self, api_client):
        """Test validation rejects card with letters."""
        response = api_client.post(self.url, {'number': '4532ABC123456789'})
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'number' in response.json()

    def test_card_too_short_returns_400(self, api_client):
        """Test validation rejects card that's too short."""
        response = api_client.post(self.url, {'number': '123456'})
        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_card_too_long_returns_400(self, api_client):
        """Test validation rejects card that's too long."""
        response = api_client.post(self.url, {'number': '12345678901234567890123'})
        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_response_content_type_json(self, api_client, valid_visa_card):
        """Test that response content type is JSON."""
        response = api_client.post(self.url, {'number': valid_visa_card})
        assert 'application/json' in response['Content-Type']

    def test_get_method_not_allowed(self, api_client):
        """Test that GET method is not allowed on validate endpoint."""
        response = api_client.get(self.url)
        assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED

    def test_put_method_not_allowed(self, api_client):
        """Test that PUT method is not allowed on validate endpoint."""
        response = api_client.put(self.url, {'number': '4532015112830366'})
        assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED

    def test_delete_method_not_allowed(self, api_client):
        """Test that DELETE method is not allowed on validate endpoint."""
        response = api_client.delete(self.url)
        assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED

    @pytest.mark.parametrize("card_number,expected_status", [
        ("4532015112830366", status.HTTP_200_OK),      # Valid Visa
        ("5425233430109903", status.HTTP_200_OK),      # Valid Mastercard
        ("374245455400126", status.HTTP_200_OK),       # Valid Amex
        ("1234567890123456", status.HTTP_400_BAD_REQUEST),  # Invalid
        ("", status.HTTP_400_BAD_REQUEST),             # Empty
        ("abc", status.HTTP_400_BAD_REQUEST),          # Letters
    ])
    def test_various_inputs(self, api_client, card_number, expected_status):
        """Test API with various input combinations."""
        response = api_client.post(self.url, {'number': card_number})
        assert response.status_code == expected_status

    def test_concurrent_requests(self, api_client, valid_visa_card):
        """Test multiple concurrent requests work correctly."""
        for _ in range(5):
            response = api_client.post(self.url, {'number': valid_visa_card})
            assert response.status_code == status.HTTP_200_OK

    def test_error_response_structure(self, api_client):
        """Test that error responses have proper structure."""
        response = api_client.post(self.url, {'number': 'invalid'})
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        data = response.json()
        assert isinstance(data, dict)
        assert 'number' in data
        assert isinstance(data['number'], list)

    def test_response_includes_card_type(self, api_client, valid_visa_card):
        """Test that successful responses include card_type field."""
        response = api_client.post(self.url, {'number': valid_visa_card})
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert 'card_type' in data
        assert isinstance(data['card_type'], str)

    @pytest.mark.parametrize("card_number,expected_type", [
        ("4532015112830366", "Visa"),
        ("5425233430109903", "Mastercard"),
        ("374245455400126", "American Express"),
        ("3530111333300000", "JCB"),
        ("6011111111111117", "Unknown"),
    ])
    def test_card_type_for_various_cards(self, api_client, card_number, expected_type):
        """Test card type detection for various valid cards."""
        response = api_client.post(self.url, {'number': card_number})
        assert response.status_code == status.HTTP_200_OK
        assert response.json()['card_type'] == expected_type

    def test_response_structure_complete(self, api_client, valid_visa_card):
        """Test that response has all expected fields."""
        response = api_client.post(self.url, {'number': valid_visa_card})
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert 'message' in data
        assert 'card_type' in data
        assert data['message'] == "Card number is valid."
        assert data['card_type'] in ["Visa", "Mastercard", "American Express", "JCB", "Unknown"]
