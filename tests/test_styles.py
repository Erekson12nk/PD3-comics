"""Тесты оформления: темы и локальные стили."""
from django.test import TestCase
from django.urls import reverse


class StylesTest(TestCase):
    def test_theme_switch_is_remembered(self):
        self.client.get(reverse("games:catalog"), {"theme": "retro"})
        resp = self.client.get(reverse("pages:news"))
        self.assertContains(resp, "css/themes/retro.css")
        resp = self.client.get(reverse("pages:news"), {"theme": "нет-такой"})
        self.assertContains(resp, "css/themes/retro.css")

    def test_styles_are_local(self):
        """Стили и шрифты лежат в проекте: сайт открывается без интернета (например, на защите)."""
        html = self.client.get(reverse("games:catalog")).content.decode()
        self.assertNotIn("cdn.jsdelivr.net", html)
        self.assertNotIn("fonts.googleapis.com", html)
        self.assertIn("vendor/fonts/fonts.css", html)
