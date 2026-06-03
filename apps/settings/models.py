from django.db import models


class Header(models.Model):
    logo = models.ImageField(upload_to="logo", verbose_name="Лого")
    phone_number = models.CharField(
        max_length=25,
        verbose_name="Номер телефона",
        help_text="Номер должен начинаться с +996",
    )
    location = models.TextField(verbose_name="Локация")
    opening_hours = models.TextField(verbose_name="Время работы")
    link_google = models.URLField(verbose_name="Ссылка на Google Play", blank=True)
    link_apple = models.URLField(verbose_name="Ссылка на App Store", blank=True)
    whatsapp = models.URLField(verbose_name='Ссылка на Whatsapp', blank=True, null=True)
    image_app = models.ImageField(upload_to="app", verbose_name="Фото Приложений", blank=True, null=True)
    description_app = models.TextField(verbose_name="Описание приложений ", blank=True, null=True) 
    description_tariff = models.TextField(verbose_name="Описание Тариф", blank=True, null=True) 
    delivery_tariff = models.TextField(verbose_name="Доставка в Баткен", blank=True, null=True) 
    max_weigth = models.IntegerField(verbose_name="Максимальный Вес", blank=True, null=True)
    max_length = models.IntegerField(verbose_name="Максимальный Длина", blank=True, null=True)
    max_width = models.IntegerField(verbose_name="Максимальный Ширина", blank=True, null=True)
    max_heigth = models.IntegerField(verbose_name="Максимальный высота", blank=True, null=True)


    def __str__(self):
        return self.location

    class Meta:
        verbose_name = "Хэдер"
        verbose_name_plural = "Хэдеры"


class Settings(models.Model):
    title = models.CharField(max_length=250, verbose_name="Заголовок баннера")
    description = models.TextField(verbose_name="Описание баннера")
    image = models.ImageField(upload_to="banner")
    description_about = models.TextField(verbose_name="Описание о нас")
    image_about = models.ImageField(upload_to="settings", verbose_name="Фото о нас")
    faq_description = models.TextField(verbose_name="Описание FAQ")
    image_services = models.ImageField(upload_to="services", verbose_name="Фото Услуги", blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Настройка"
        verbose_name_plural = "Настройки"


class Statistic(models.Model):
    title = models.CharField(max_length=155, verbose_name="Заголовок")
    stats = models.CharField(max_length=155, verbose_name="Статистика")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Статистика"
        verbose_name_plural = "Статистики"


class Services(models.Model):
    title = models.TextField(verbose_name="Заголовок", blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Услуга"
        verbose_name_plural = "Услуги"


class Tariff(models.Model):
    image = models.ImageField(upload_to="tariff", verbose_name="Фото")
    title = models.CharField(max_length=155, verbose_name="Заголовок")
    description = models.TextField(verbose_name="Описание")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Тариф"
        verbose_name_plural = "Тарифы"


class CustomerJourney(models.Model):
    title = models.CharField(max_length=155, verbose_name="Заголовок")
    description = models.TextField(verbose_name="Описание")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Клиентский путь"
        verbose_name_plural = "Клиентские пути"


class Raion(models.Model):
    title = models.CharField(max_length=155, verbose_name="Область")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Область"
        verbose_name_plural = "Области"


class City(models.Model):
    region = models.ForeignKey(
        Raion, on_delete=models.CASCADE, related_name="cities", verbose_name="Область"
    )
    title = models.CharField(max_length=155, verbose_name="Город / Район")
    has_delivery = models.BooleanField(default=True, verbose_name="Есть выкуп")

    def __str__(self):
        return f"{self.title} ({self.region.title})"

    class Meta:
        verbose_name = "Город / Район"
        verbose_name_plural = "Города / Районы"


class FAQ(models.Model):
    title = models.CharField(max_length=155, verbose_name="Заголовок")
    description = models.TextField(verbose_name="Описание")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Часто задаваемые вопросы"
        verbose_name_plural = "Часто задаваемые вопросы"


class DeliverySettings(models.Model):
    fragile_extra = models.CharField(
        max_length=50,
        default="20",
        help_text="Наценка за хрупкий товар",
        verbose_name="Наценка (хрупкий товар)"
    )
    batken_extra = models.CharField(
        max_length=50,
        default="50",
        help_text="Наценка для Баткенской области",
        verbose_name="Наценка (Баткен)"
    )

    price_0_5 = models.CharField(
        max_length=50,
        default="300",
        verbose_name="Цена (0–5 кг)"
    )
    price_5_10 = models.CharField(
        max_length=50,
        default="350",
        verbose_name="Цена (5–10 кг)"
    )
    price_10_15 = models.CharField(
        max_length=50,
        default="400",
        verbose_name="Цена (10–15 кг)"
    )
    price_15_20 = models.CharField(
        max_length=50,
        default="450",
        verbose_name="Цена (15–20 кг)"
    )
    extra_per_5kg = models.CharField(
        max_length=50,
        default="75",
        verbose_name="Доплата за каждые 5 кг после 25 кг"
    )

    min_height = models.CharField(
        max_length=50,
        default="15",
        verbose_name="Минимальная высота (см)"
    )

    def __str__(self):
        return "Настройки доставки"

    def get_float(self, field_name: str) -> float:
        value = getattr(self, field_name, "0")
        try:
            return float(value)
        except ValueError:
            return 0.0

    class Meta:
        verbose_name = "Настройка доставки"
        verbose_name_plural = "Настройки доставки"
