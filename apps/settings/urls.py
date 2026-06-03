from django.urls import path

from apps.settings.views import LandingAPI, DeliveryCalculatorAPIView


urlpatterns = [
    path("landing/", LandingAPI.as_view(), name="landing-api"),
    path("calculator/", DeliveryCalculatorAPIView.as_view(), name='calculator')
]
