from django.urls import path

from . import views

app_name = "pages"
urlpatterns = [
    path("", views.placeholder, {"name": "map"}, name="map"),
    path("consoles/", views.placeholder, {"name": "consoles"}, name="consoles"),
    path("events/", views.placeholder, {"name": "events"}, name="events"),
    path("news/", views.placeholder, {"name": "news"}, name="news"),
    path("account/", views.placeholder, {"name": "account"}, name="account"),
    path("panel/", views.placeholder, {"name": "panel"}, name="panel"),
]
