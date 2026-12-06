from django.contrib import admin

from .models import BoardGame


@admin.register(BoardGame)
class BoardGameAdmin(admin.ModelAdmin):
    list_display = ("title", "genre", "price", "copies", "is_expansion")
    list_editable = ("price", "copies")
    list_filter = ("genre", "is_expansion")
    search_fields = ("title",)
