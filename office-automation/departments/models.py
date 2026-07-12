from django.db import models
from core.models.base import BaseModel

class Department(BaseModel):

    name = models.CharField(
        max_length=200,
        unique=True,
        verbose_name="نام واحد"
    )

    code = models.CharField(
        max_length=20,
        unique=True,
        verbose_name="کد واحد"
    )

    manager = models.CharField(
        max_length=200,
        blank=True,
        verbose_name="نام مدیر"
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="فعال"
    )

    class Meta:

        ordering = ["name"]

        verbose_name = "واحد سازمانی"

        verbose_name_plural = "واحدهای سازمانی"

    def __str__(self):

        return self.name