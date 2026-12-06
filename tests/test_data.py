"""Тест данных каталога: загрузка 329 игр из сохраненной копии списка Tesera."""
import os

from django.core.management import call_command
from django.test import TestCase

from games.models import BoardGame


class CatalogDataTest(TestCase):
    def test_import_from_saved_copy(self):
        with open(os.devnull, "w") as quiet:
            call_command("import_tesera", "--offline", stdout=quiet)
            self.assertEqual(BoardGame.objects.count(), 329)
            call_command("import_tesera", "--offline", stdout=quiet)
        self.assertEqual(BoardGame.objects.count(), 329)  # повторная загрузка не дублирует игры
