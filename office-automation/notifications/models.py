from django.contrib.auth.models import User
from django.db import models

from core.models.base import BaseModel


class Notification(BaseModel):

    receiver = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="notifications",
        verbose_name="گیرنده",
    )

    title = models.CharField(
        max_length=200,
        verbose_name="عنوان",
    )

    body = models.TextField(
        blank=True,
        verbose_name="متن",
    )

    url = models.CharField(
        max_length=300,
        blank=True,
        verbose_name="آدرس",
    )

    is_read = models.BooleanField(
        default=False,
        verbose_name="خوانده شده",
    )

    class Meta:

        ordering = ["-created_at"]

        verbose_name = "اعلان"

        verbose_name_plural = "اعلان‌ها"

    def __str__(self):

        return self.title