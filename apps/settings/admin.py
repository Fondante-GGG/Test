from django.contrib import admin
from modeltranslation.admin import TabbedTranslationAdmin

from apps.settings import translation  # noqa: F401  # важно для modeltranslation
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
    DeliverySettings,
)

@admin.register(DeliverySettings)
class DeliverySettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Наценки", {
            "fields": ("fragile_extra", "batken_extra"),
            "description": "Проценты/суммы наценок",
        }),
        ("Базовые цены", {
            "fields": ("price_0_5", "price_5_10", "price_10_15", "price_15_20", "extra_per_5kg"),
        }),
        ("Габариты", {
            "fields": ("min_height",),
        }),
    )
    list_display = ("__str__", "fragile_extra", "batken_extra", "price_0_5", "min_height")


@admin.register(Header)
class HeaderAdmin(TabbedTranslationAdmin):
    fieldsets = (
        ("Основное", {
            "fields": ("logo", "phone_number", "location", "opening_hours")
        }),
        ("Мобильные приложения", {
            "fields": ("link_google", "link_apple", "image_app", "whatsapp", "description_app")
        }),
        ("Описание калькулятора", {
            "fields": ("description_tariff", "delivery_tariff")
        }),
        ("калькулятора", {
            "fields": ("max_weigth", "max_length", "max_width", "max_heigth")
        }),
    )
    list_display = ("location", "phone_number")
    search_fields = ("location", "phone_number")


@admin.register(Settings)
class SettingsAdmin(TabbedTranslationAdmin):
    fieldsets = (
        ("Баннер", {
            "fields": ("title", "description", "image"),
        }),
        ("О нас", {
            "fields": ("description_about", "image_about"),
        }),
        ("FAQ", {
            "fields": ("faq_description",),
        }),
        ("Services Photo", {
            "fields": ("image_services",),
        }),
    )
    list_display = ("title",)
    search_fields = ("title",)

@admin.register(Statistic)
class StatisticAdmin(TabbedTranslationAdmin):
    fieldsets = (
        ("Данные", {
            "fields": ("title", "stats"),
        }),
    )
    list_display = ("title", "stats")
    search_fields = ("title", "stats")


@admin.register(Services)
class ServicesAdmin(TabbedTranslationAdmin):
    fields = ("title",)
    list_display = ("title",)
    search_fields = ("title",)


@admin.register(Tariff)
class TariffAdmin(TabbedTranslationAdmin):
    fieldsets = (
        ("Основное", {
            "fields": ("image", "title", "description"),
        }),
    )
    list_display = ("title",)
    search_fields = ("title", "description")


@admin.register(CustomerJourney)
class CustomerJourneyAdmin(TabbedTranslationAdmin):
    fields = ("title", "description")
    list_display = ("title",)
    search_fields = ("title", "description")


class CityInline(admin.TabularInline):
    model = City
    extra = 1
    fields = ("title", "has_delivery")
    show_change_link = True


@admin.register(Raion)
class RaionAdmin(TabbedTranslationAdmin):
    list_display = ("title",)
    search_fields = ("title",)


@admin.register(City)
class CityAdmin(TabbedTranslationAdmin):
    list_display = ("title", "region", "has_delivery")
    list_filter = ("region", "has_delivery")
    search_fields = ("title",)


@admin.register(FAQ)
class FAQAdmin(TabbedTranslationAdmin):
    fields = ("title", "description")
    list_display = ("title",)
    search_fields = ("title", "description")

    def has_add_permission(self, request):
        if FAQ.objects.count() >= 5:
            return False
        return super().has_add_permission(request)

