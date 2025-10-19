from django.urls import path

from card import views


urlpatterns = [
    path('validate/', views.CardValidateAPIView.as_view(), name='validate-card'),
]
