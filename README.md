# ПД3 · Комикс: сайт антикафе «Комикс»

**Статус:** В разработке
**Учебная группа:** К-ИСП-243
**Учебный год:** 2026–2027

Курсовой проект по дисциплине «Проектная деятельность 3»: веб-сайт для антикафе «Комикс» (Новокузнецк).
Здесь основа проекта на Django и автоматические тесты, разделы сайта добавляются по плану работы с репозиторием.

## Запуск

```bash
git clone https://github.com/Erekson12nk/PD3-comics.git
cd PD3-comics
py -3 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py test tests
```
