from apps.settings.models import DeliverySettings

def calculate_delivery_price(weight, length, width, height):
    settings = DeliverySettings.objects.first()
    if not settings:
        raise ValueError("Не найдены настройки доставки. Добавьте их через админку.")

    height = max(height, settings.get_float("min_height"))

    volumetric_weight = (length * width * height) / 3000
    chargeable_weight = max(weight, volumetric_weight)

    price_table = [
        (5, settings.get_float("price_0_5")),
        (10, settings.get_float("price_5_10")),
        (15, settings.get_float("price_10_15")),
        (20, settings.get_float("price_15_20")),
        (25, settings.get_float("price_15_20") + 50),
    ]

    for limit, price in price_table:
        if chargeable_weight <= limit:
            final_price = price
            break
    else:
        extra_blocks = ((chargeable_weight - 25) // 5 + 1)
        extra_price = extra_blocks * settings.get_float("extra_per_5kg")
        final_price = settings.get_float("price_15_20") + extra_price

    return {
        "price": round(final_price, 2),
        "chargeable_weight": round(chargeable_weight, 2),
        "volumetric_weight": round(volumetric_weight, 2),
    }