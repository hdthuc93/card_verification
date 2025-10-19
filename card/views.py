from rest_framework.views import APIView
from rest_framework.response import Response

from card.serializers import CardSerializer
from card.services import get_card_type


class CardValidateAPIView(APIView):
    def post(self, request, format=None):
        serializer = CardSerializer(data=request.data)
        if serializer.is_valid():
            card_type = get_card_type(serializer.validated_data['number'])
            return Response({"message": "Card number is valid.", "card_type": card_type}, status=200)
        return Response(serializer.errors, status=400)
