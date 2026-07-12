from django.db import models
from django.contrib.auth.models import User

from core.models.base import BaseModel
from requests_app.models import Request


class Attachment(BaseModel):

    request = models.ForeignKey(
        Request,
        on_delete=models.CASCADE,
        related_name="attachments",
        verbose_name="درخواست"
    )

    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name="بارگذاری کننده"
    )

    file = models.FileField(
        upload_to="requests/%Y/%m/",
        verbose_name="فایل"
    )

    title = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="عنوان فایل"
    )

    class Meta:

        ordering = ["-created_at"]

        verbose_name = "پیوست"

        verbose_name_plural = "پیوست‌ها"

    def __str__(self):

        if self.title:
            return self.title

        return self.file.name