from django.contrib import admin
from .models import Request


@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'customer',
        'creator',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'customer',
        'created_at',
    )

    search_fields = (
        'title',
        'body',
        'customer',
    )

    list_per_page = 20