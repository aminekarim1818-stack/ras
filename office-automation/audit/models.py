from django.db import models
from django.contrib.auth.models import User

from core.models.base import BaseModel


class AuditLog(BaseModel):

    ACTIONS = [

        ("create", "ایجاد"),

        ("update", "ویرایش"),

        ("delete", "حذف"),

        ("login", "ورود"),

        ("logout", "خروج"),

        ("forward", "ارجاع"),

        ("upload", "آپلود فایل"),

        ("download", "دانلود فایل"),

    ]

    user = models.ForeignKey(

        User,

        on_delete=models.SET_NULL,

        null=True,

        blank=True,

        verbose_name="کاربر",

    )

    action = models.CharField(

        max_length=30,

        choices=ACTIONS,

        verbose_name="عملیات",

    )

    model_name = models.CharField(

        max_length=100,

        verbose_name="مدل",

    )

    object_id = models.PositiveIntegerField(

        verbose_name="شناسه رکورد"

    )

    description = models.TextField(

        blank=True,

        verbose_name="توضیحات"

    )

    ip_address = models.GenericIPAddressField(

        null=True,

        blank=True,

        verbose_name="IP"

    )

    class Meta:

        ordering = ["-created_at"]

        verbose_name = "ثبت رویداد"

        verbose_name_plural = "ثبت رویدادها"

    def __str__(self):

        return f"{self.user} - {self.get_action_display()}"