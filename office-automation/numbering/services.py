from django.db import transaction
from django.utils import timezone

from .models import Sequence


class NumberingService:

    PREFIXES = {
        "REQUEST": "REQ",
        "LETTER_IN": "IN",
        "LETTER_OUT": "OUT",
    }

    @staticmethod
    @transaction.atomic
    def next(code):

        today = timezone.localdate()

        sequence, created = (
            Sequence.objects
            .select_for_update()
            .get_or_create(
                code=code,
                defaults={
                    "current_number": 0,
                    "current_date": today,
                },
            )
        )

        if sequence.current_date != today:

            sequence.current_date = today

            sequence.current_number = 0

        sequence.current_number += 1

        sequence.save()

        prefix = NumberingService.PREFIXES.get(
            code,
            code,
        )

        return (
            f"{prefix}-"
            f"{today.strftime('%Y%m%d')}-"
            f"{sequence.current_number:06d}"
        )