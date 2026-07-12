from django.contrib.auth.models import User
from django.db import models
from core.models.base import BaseModel
from departments.models import Department
from roles.models import Role

class Profile(BaseModel):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile",
        verbose_name="کاربر"
    )

    personnel_code = models.CharField(
        max_length=20,
        unique=True,
        verbose_name="کد پرسنلی"
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="واحد سازمانی"
    )
    
    role = models.ForeignKey(
        Role,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="نقش"
    )
    
    position = models.CharField(
        max_length=200,
        blank=True,
        verbose_name="سمت"
    )

    phone = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="تلفن داخلی"
    )

    avatar = models.ImageField(
        upload_to="avatars/",
        blank=True,
        null=True,
        verbose_name="تصویر"
    )

    class Meta:

        verbose_name = "پروفایل"

        verbose_name_plural = "پروفایل کاربران"

    def __str__(self):

        return self.user.get_full_name() or self.user.username
    