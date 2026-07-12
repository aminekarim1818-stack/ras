from django.contrib.auth.models import User
from django.db import models

from core.models.base import BaseModel
from core.choices import (
    WorkflowAction,
    RequestStatus,
)
from requests_app.models import Request


class Workflow(BaseModel):
    """
    تاریخچه گردش کار درخواست
    """

    request = models.ForeignKey(
        Request,
        on_delete=models.CASCADE,
        related_name="workflows",
        verbose_name="درخواست",
    )

    sender = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="sent_workflows",
        verbose_name="ارجاع دهنده",
    )

    receiver = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="received_workflows",
        verbose_name="ارجاع گیرنده",
    )

    action = models.CharField(
        max_length=30,
        choices=WorkflowAction.choices,
        default=WorkflowAction.CREATE,
        verbose_name="نوع عملیات",
    )

    status_before = models.CharField(
        max_length=20,
        choices=RequestStatus.choices,
        default=RequestStatus.NEW,
        verbose_name="وضعیت قبل",
    )

    status_after = models.CharField(
        max_length=20,
        choices=RequestStatus.choices,
        default=RequestStatus.NEW,
        verbose_name="وضعیت بعد",
    )

    department = models.ForeignKey(
        "departments.Department",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="واحد مقصد",
    )

    description = models.TextField(
        blank=True,
        verbose_name="توضیحات",
    )

    comment = models.TextField(
        blank=True,
        verbose_name="یادداشت داخلی",
    )

    is_read = models.BooleanField(
        default=False,
        verbose_name="مشاهده شده",
    )

    is_current = models.BooleanField(
        default=True,
        verbose_name="مرحله جاری",
    )

    class Meta:
        ordering = [
            "-created_at",
        ]

        indexes = [
            models.Index(fields=["request"]),
            models.Index(fields=["receiver"]),
            models.Index(fields=["is_current"]),
            models.Index(fields=["created_at"]),
            models.Index(fields=["action"]),
            models.Index(fields=["status_after"]),
        ]

        verbose_name = "گردش کار"
        verbose_name_plural = "گردش کار"

    def __str__(self):
        return (
            f"{self.request.tracking_code}"
            f" | {self.get_action_display()}"
            f" | {self.get_status_after_display()}"
        )