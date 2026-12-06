"""Тест демо-версии для GitHub Pages."""
import os
import tempfile
from pathlib import Path

from django.conf import settings
from django.core.management import call_command
from django.test import TestCase


class DemoBuildTest(TestCase):
    def test_build_demo(self):
        with open(os.devnull, "w") as quiet:
            call_command("import_tesera", "--offline", stdout=quiet)
            with tempfile.TemporaryDirectory() as tmp:
                try:
                    call_command("build_demo", "--out", tmp, "--base", "/PD3-comics/", stdout=quiet)
                finally:
                    settings.STATIC_DEMO = False
                catalog = (Path(tmp) / "games" / "index.html").read_text(encoding="utf-8")
                self.assertIn('href="/PD3-comics/static/css/site.css"', catalog)
                self.assertIn('id="catalog-filter"', catalog)
                self.assertEqual(catalog.count("data-exp="), 329)  # все игры на одной странице
                self.assertTrue((Path(tmp) / "consoles" / "index.html").exists())
