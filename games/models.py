from decimal import Decimal

from django.conf import settings
from django.db import models
from django.urls import reverse


class BoardGame(models.Model):
    """Настольная игра из каталога. Данные загружаются из списка заведения на Tesera."""
    title = models.CharField("название", max_length=150)
    description = models.TextField("краткое описание", blank=True)
    genre = models.CharField("жанр", max_length=60, blank=True)
    players_min = models.PositiveSmallIntegerField("игроков от", default=2)
    players_max = models.PositiveSmallIntegerField("игроков до", default=4)
    play_time = models.PositiveSmallIntegerField("время партии, мин", default=60)
    age_min = models.PositiveSmallIntegerField("возраст от", null=True, blank=True)
    year = models.PositiveSmallIntegerField("год выпуска", null=True, blank=True)
    image_url = models.URLField("ссылка на изображение", blank=True)
    price = models.DecimalField("стоимость игры, руб.", max_digits=9, decimal_places=2, default=0)
    copies = models.PositiveSmallIntegerField("экземпляров в антикафе", default=1)
    tesera_id = models.PositiveIntegerField("номер игры на Tesera", null=True, blank=True, unique=True)
    is_expansion = models.BooleanField("дополнение", default=False)

    class Meta:
        verbose_name = "настольная игра"
        verbose_name_plural = "настольные игры"
        ordering = ["title"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("games:detail", args=[self.pk])

    @property
    def rent_price(self):
        """Стоимость аренды за сутки — процент от цены игры (по умолчанию 10)."""
        value = self.price * Decimal(settings.RENT_PERCENT_PER_DAY) / 100
        return value.quantize(Decimal("1"))

    def tesera_url(self):
        return f"https://tesera.ru/game/{self.tesera_id}/" if self.tesera_id else ""

    def players_text(self):
        if self.players_min == self.players_max:
            return str(self.players_min)
        return f"{self.players_min}–{self.players_max}"
