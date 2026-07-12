from django.db import models

from core.models.base import BaseModel


class Sequence(BaseModel):

    code = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="کد"
    )

    current_number = models.PositiveIntegerField(
        default=0,
        verbose_name="شماره فعلی"
    )

    current_date = models.DateField(
        verbose_name="تاریخ"
    )

    class Meta:

        verbose_name = "سریال"

        verbose_name_plural = "سریال‌ها"

    def __str__(self):

        return self.code