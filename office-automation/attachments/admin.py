from django.contrib import admin

from .models import Attachment


@admin.register(Attachment)
class AttachmentAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "request",
        "uploaded_by",
        "created_at",
    )

    search_fields = (
        "title",
    )