from django.db import models
from core.models.base import BaseModel

class BaseModel(BaseModel):

    is_active = models.BooleanField(
        default=True,
        verbose_name="فعال"
    )

    class Meta:
        abstract = True