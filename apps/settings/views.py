from django.conf import settings
from django.core.cache import cache
from rest_framework.response import Response
from rest_framework.views import APIView
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

from apps.settings.models import (
    FAQ,
    CustomerJourney,
    Header,
    Services,
    Settings,
    Statistic,
    Tariff,
    Raion,
)
from apps.settings.serilaizers import (
    CustomerJourneySerializer,
    FAQSerializer,
    HeaderSerilaizers,
    ServicesSerializer,
    SettingsSerializer,
    StatisticSerializer,
    TariffSerializer,
    RegionWithCitiesSerializer,
)
from apps.settings.delivery_calculator import calculate_delivery_price

class LandingAPI(APIView):
    def get(self, request, *args, **kwargs):
        data = {
            "header": HeaderSerilaizers(
                Header.objects.all(), many=True, context={"request": request}
            ).data,
            "settings": SettingsSerializer(
                Settings.objects.all(), many=True, context={"request": request}
            ).data,
            "statistic": StatisticSerializer(
                Statistic.objects.all(), many=True, context={"request": request}
            ).data,
            "services": ServicesSerializer(
                Services.objects.all(), many=True, context={"request": request}
            ).data,
            "tariff": TariffSerializer(
                Tariff.objects.all(), many=True, context={"request": request}
            ).data,
            "customer_journey": CustomerJourneySerializer(
                CustomerJourney.objects.all(), many=True, context={"request": request}
            ).data,
            "city": RegionWithCitiesSerializer(
                Raion.objects.prefetch_related("cities").all(),
                many=True,
                context={"request": request},
            ).data,
            "faq": FAQSerializer(
                FAQ.objects.all(), many=True, context={"request": request}
            ).data,
        }

        return Response(data)



@method_decorator(csrf_exempt, name='dispatch')
class DeliveryCalculatorAPIView(APIView):
    def post(self, request):
        try:
            weight = float(request.data.get("weight", 0))
            length = float(request.data.get("length", 0))
            width = float(request.data.get("width", 0))
            height = float(request.data.get("height", 0))

            max_value = 10000 
            if any(v > max_value for v in [weight, length, width, height]):
                return Response(
                    {"error": f"Значения не могут превышать {max_value}. Проверьте введённые данные."},
                    status=400
                )

            if any(v < 0 for v in [weight, length, width, height]):
                return Response(
                    {"error": "Значения не могут быть отрицательными."},
                    status=400
                )
            data = calculate_delivery_price(weight, length, width, height)
            return Response(data)
        except ValueError:
            return Response({"error": "Некорректные данные. Проверьте формат чисел."}, status=400)
        except Exception as e:
            return Response({"error": str(e)}, status=400)