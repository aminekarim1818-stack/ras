from django.contrib.auth.models import User
from django.db import models

from core.models.base import BaseModel
from core.choices import (
    RequestPriority,
    RequestStatus,
)
from numbering.services import NumberingService


class Request(BaseModel):
    """
    مدل اصلی درخواست
    """

    title = models.CharField(
        max_length=200,
        verbose_name="عنوان درخواست",
    )

    body = models.TextField(
        verbose_name="متن درخواست",
    )

    customer = models.CharField(
        max_length=200,
        verbose_name="سفارش دهنده",
    )

    priority = models.CharField(
        max_length=20,
        choices=RequestPriority.choices,
        default=RequestPriority.NORMAL,
        verbose_name="اولویت",
    )

    status = models.CharField(
        max_length=20,
        choices=RequestStatus.choices,
        default=RequestStatus.NEW,
        verbose_name="وضعیت",
    )

    tracking_code = models.CharField(
        max_length=30,
        unique=True,
        editable=False,
        verbose_name="کد رهگیری",
    )

    creator = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="created_requests",
        verbose_name="ثبت کننده",
    )

    assigned_to = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_requests",
        verbose_name="ارجاع شده به",
    )

    current_owner = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="owned_requests",
        verbose_name="مسئول فعلی",
    )

    attachment = models.FileField(
        upload_to="requests/",
        blank=True,
        null=True,
        verbose_name="پیوست",
    )

    def save(self, *args, **kwargs):
        """
        تولید خودکار شماره رهگیری
        """

        if not self.tracking_code:
            self.tracking_code = NumberingService.next(
                "REQUEST"
            )

        super().save(*args, **kwargs)

    class Meta:

        ordering = [
            "-created_at",
        ]

        verbose_name = "درخواست"

        verbose_name_plural = "درخواست‌ها"

    def __str__(self):

        return f"{self.tracking_code} - {self.title}"