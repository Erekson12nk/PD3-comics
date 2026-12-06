"""
python manage.py build_demo — собрать демо-версию сайта из готовых HTML-файлов (для GitHub Pages).

Демо открывается по ссылке на любом компьютере, сервер для нее не нужен. Поиск и фильтры каталога
и переключение тем в ней работают в браузере (переменная DEMO в шаблонах).

  --out    папка для сборки (по умолчанию demo_build)
  --base   адрес сайта от корня домена, для GitHub Pages это /имя-репозитория/
"""
import re
import shutil
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand
from django.test import Client

from games.models import BoardGame


class Command(BaseCommand):
    help = "Собирает демо-версию сайта для GitHub Pages"

    def add_arguments(self, parser):
        parser.add_argument("--out", default="demo_build")
        parser.add_argument("--base", default="/PD3-comics/")

    def handle(self, *args, out, base, **options):
        settings.STATIC_DEMO = True
        if "testserver" not in settings.ALLOWED_HOSTS:
            settings.ALLOWED_HOSTS.append("testserver")
        out = Path(out)
        base = "/" + base.strip("/") + "/" if base.strip("/") else "/"
        shutil.rmtree(out, ignore_errors=True)
        client = Client()

        pages = ["/", "/games/", "/consoles/", "/events/", "/news/", "/account/", "/panel/"]
        pages += [f"/games/{pk}/" for pk in BoardGame.objects.values_list("pk", flat=True)]
        for url in pages:
            resp = client.get(url)
            if resp.status_code != 200:
                self.stderr.write(f"{url}: {resp.status_code}")
                continue
            html = resp.content.decode("utf-8")
            if base != "/":
                html = re.sub(r'(href|src|action)="/(?!/)', rf'\1="{base}', html)
            target = out / url.strip("/") / "index.html"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(html, encoding="utf-8")

        shutil.copytree(settings.BASE_DIR / "static", out / "static")
        (out / ".nojekyll").write_text("")  # GitHub Pages отдает файлы как есть
        shutil.copy(out / "index.html", out / "404.html")
        self.stdout.write(self.style.SUCCESS(f"Готово: {len(pages)} страниц в {out}"))
