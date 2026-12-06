"""Тема оформления. Сейчас выбирается внизу страницы (?theme=...) и запоминается в сессии.
Позже каждой вкладке можно задать свою тему: передать "theme" в контекст ее страницы."""
from django.conf import settings

THEMES = {"comics": "Комикс", "retro": "Ретро-аркада", "tavern": "Таверна", "neon": "Неон"}


def theme(request):
    chosen = request.GET.get("theme")
    if chosen in THEMES:
        request.session["theme"] = chosen
    return {"theme": request.session.get("theme", "comics"), "THEMES": THEMES,
            "DEMO": getattr(settings, "STATIC_DEMO", False)}
