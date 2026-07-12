from django.db import models
from core.models.base import BaseModel


class Permission(BaseModel):

    name = models.CharField(
        max_length=100,
        unique=True,
    )

    code = models.CharField(
        max_length=100,
        unique=True,
    )

    class Meta:
        ordering = ["name"]
        verbose_name = "مجوز"
        verbose_name_plural = "مجوزها"

    def __str__(self):
        return self.name


class Role(BaseModel):

    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="نام نقش",
    )

    code = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="کد نقش",
    )

    description = models.TextField(
        blank=True,
        verbose_name="توضیحات",
    )

    permissions = models.ManyToManyField(
        Permission,
        blank=True,
        related_name="roles",
        verbose_name="مجوزها",
    )

    class Meta:
        ordering = ["name"]
        verbose_name = "نقش"
        verbose_name_plural = "نقش‌ها"

    def __str__(self):
        return self.name