"""Тесты каталога настольных игр (модуль 2)."""
from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from games.models import BoardGame


class CatalogTest(TestCase):
    def setUp(self):
        self.game = BoardGame.objects.create(title="Каркассон", price=Decimal("1990"), genre="семейная",
                                             players_min=2, players_max=5)
        BoardGame.objects.create(title="Каркассон. Королевский подарок", genre="дополнение", is_expansion=True)

    def test_rent_price_is_ten_percent(self):
        self.assertEqual(self.game.rent_price, Decimal("199"))

    def test_catalog_search_and_expansions(self):
        def found(**params):
            return self.client.get(reverse("games:catalog"), params).context["total"]

        self.assertEqual(found(q="Каркас"), 1)
        self.assertEqual(found(q="Каркас", exp="1"), 2)  # дополнение видно только с галочкой
        self.assertEqual(found(players="6"), 0)

    def test_game_detail_and_missing_game(self):
        resp = self.client.get(self.game.get_absolute_url())
        self.assertContains(resp, "Аренда 199")
        self.assertContains(resp, "Взять домой")  # блок-заглушка аренды
        self.assertEqual(self.client.get("/games/99999/").status_code, 404)
