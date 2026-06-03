from rest_framework import serializers
from apps.settings.models import (
    FAQ,
    City,
    CustomerJourney,
    Header,
    Raion,
    Services,
    Settings,
    Statistic,
    Tariff,
)


class HeaderSerilaizers(serializers.ModelSerializer):
    logo = serializers.SerializerMethodField()
    image_app = serializers.SerializerMethodField()

    class Meta:
        model = Header
        fields = [
            "logo", "phone_number", "location", "opening_hours",
            "image_app", "whatsapp", "link_apple", "link_google",
            "description_app", "description_tariff", "delivery_tariff",
            "max_weigth", "max_length", "max_width", "max_heigth"
        ]

    def get_logo(self, obj):
        request = self.context.get("request")
        return request.build_absolute_uri(obj.logo.url) if obj.logo and request else None

    def get_image_app(self, obj):
        request = self.context.get("request")
        return request.build_absolute_uri(obj.image_app.url) if obj.image_app and request else None


class SettingsSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    image_about = serializers.SerializerMethodField()
    image_services = serializers.SerializerMethodField()

    class Meta:
        model = Settings
        fields = [
            "title",
            "description",
            "image",
            "description_about",
            "image_about",
            "faq_description",
            "image_services",
        ]

    def get_image(self, obj):
        request = self.context.get("request")
        return request.build_absolute_uri(obj.image.url) if obj.image and request else None

    def get_image_about(self, obj):
        request = self.context.get("request")
        return request.build_absolute_uri(obj.image_about.url) if obj.image_about and request else None

    def get_image_services(self, obj):
        request = self.context.get("request")
        return request.build_absolute_uri(obj.image_services.url) if obj.image_services and request else None


class StatisticSerializer(serializers.ModelSerializer):
    class Meta:
        model = Statistic
        fields = ["title", "stats"]


class ServicesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Services
        fields = ["title"]


class TariffSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    class Meta:
        model = Tariff
        fields = ["title", "description", "image"]

    def get_image(self, obj):
        request = self.context.get("request")
        return request.build_absolute_uri(obj.image.url) if obj.image and request else None


class CustomerJourneySerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerJourney
        fields = ["title", "description"]


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ["title", "has_delivery"]


class RaionSerializer(serializers.ModelSerializer):
    cities = CitySerializer(many=True, read_only=True)

    class Meta:
        model = Raion
        fields = ["title", "cities"]


class RegionWithCitiesSerializer(serializers.ModelSerializer):
    locations = serializers.SerializerMethodField()

    class Meta:
        model = Raion
        fields = ["title", "locations"]

    def get_locations(self, obj):
        return list(obj.cities.values_list("title", flat=True))


class FAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = FAQ
        fields = ["title", "description"]
