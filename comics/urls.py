from django.contrib import admin
from django.urls import path

urlpatterns = [
    path("admin/", admin.site.urls),
]

admin.site.site_header = "Com!cs — администрирование"
admin.site.site_title = "Com!cs"
