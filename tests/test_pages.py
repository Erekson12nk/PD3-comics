"""Тесты заглушек разделов."""
from django.test import TestCase
from django.urls import reverse


class PagesTest(TestCase):
    def test_all_pages_open(self):
        for name in ["pages:map", "pages:consoles", "pages:events", "pages:news", "pages:account", "pages:panel",
                     "games:catalog"]:
            self.assertEqual(self.client.get(reverse(name)).status_code, 200, name)

    def test_placeholders_describe_blocks(self):
        resp = self.client.get(reverse("pages:map"))
        self.assertContains(resp, "Заглушка")
        self.assertContains(resp, "Интерактивная карта заведения")
