"""
Integration tests for the full card validation flow.
"""
import pytest
from django.urls import reverse
from rest_framework import status


@pytest.mark.django_db
@pytest.mark.integration
class TestCardValidationFlow:
    """Test the complete card validation workflow."""

    def test_end_to_end_valid_card_flow(self, api_client):
        """Test complete flow with valid card from request to response."""
        # Arrange
        url = reverse('validate-card')
        payload = {'number': '4532015112830366'}

        # Act
        response = api_client.post(url, payload, format='json')

        # Assert
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data['message'] == "Card number is valid."
        assert 'card_type' in data
        assert data['card_type'] == "Visa"

    def test_end_to_end_invalid_card_flow(self, api_client):
        """Test complete flow with invalid card from request to response."""
        # Arrange
        url = reverse('validate-card')
        payload = {'number': '1234567890123456'}

        # Act
        response = api_client.post(url, payload, format='json')

        # Assert
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        data = response.json()
        assert 'number' in data
        assert any('Invalid card number' in str(error) for error in data['number'])

    def test_multiple_sequential_validations(self, api_client):
        """Test multiple sequential card validations maintain consistency."""
        url = reverse('validate-card')
        test_cases = [
            ('4532015112830366', status.HTTP_200_OK, 'Visa'),
            ('1234567890123456', status.HTTP_400_BAD_REQUEST, None),
            ('5425233430109903', status.HTTP_200_OK, 'Mastercard'),
            ('374245455400126', status.HTTP_200_OK, 'American Express'),
            ('3530111333300000', status.HTTP_200_OK, 'JCB'),
        ]

        for card_number, expected_status, expected_type in test_cases:
            response = api_client.post(url, {'number': card_number}, format='json')
            assert response.status_code == expected_status
            if expected_status == status.HTTP_200_OK:
                assert response.json()['card_type'] == expected_type
