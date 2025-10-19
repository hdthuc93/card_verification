from rest_framework import serializers

from card.services import check_luhn


class CardSerializer(serializers.Serializer):
    number = serializers.CharField(required=True, min_length=12, max_length=19)

    def validate_number(self, card_number):
        card_number = card_number.replace(" ", "").replace("-", "")
        if not card_number.isdigit():
            raise serializers.ValidationError("Card number must contain only digits.")
        if not check_luhn(card_number):
            raise serializers.ValidationError("Invalid card number.")

        return card_number
