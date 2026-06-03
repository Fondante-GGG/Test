from modeltranslation.translator import TranslationOptions, register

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
    Raion,
    City
)


@register(Header)
class HeaderTranslationOptions(TranslationOptions):
    fields = ("location", "opening_hours", 'description_app', 'description_tariff', 'delivery_tariff')


@register(Settings)
class SettingsTranslationOptions(TranslationOptions):
    fields = ("title", "description", "description_about", "faq_description")


@register(Statistic)
class StatisticTranslationOptions(TranslationOptions):
    fields = ("title",)


@register(Services)
class ServicesTranslationOptions(TranslationOptions):
    fields = ("title",)


@register(Tariff)
class TariffTranslationOptions(TranslationOptions):
    fields = ("title", "description")


@register(CustomerJourney)
class CustomerJourneyTranslationOptions(TranslationOptions):
    fields = ("title", "description")

@register(FAQ)
class FAQTranslationOptions(TranslationOptions):
    fields = ("title", "description")

@register(Raion)
class RaionTranslationOptions(TranslationOptions):
    fields = ("title", )

@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ("title", )