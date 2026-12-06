from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("games/", include("games.urls")),
    path("", include("pages.urls")),
]

admin.site.site_header = "Com!cs — администрирование"
admin.site.site_title = "Com!cs"
