"""Тесты основы проекта (Градобоев Д. А.). Запуск: python manage.py test tests"""
from django.test import TestCase


class BaseTest(TestCase):
    def test_admin_login_opens(self):
        self.assertEqual(self.client.get("/admin/login/").status_code, 200)
