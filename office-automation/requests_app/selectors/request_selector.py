from django.db.models import Count

from core.selectors.base_selector import BaseSelector
from requests_app.models import Request


class RequestSelector(BaseSelector):
    """
    خواندن اطلاعات درخواست‌ها
    """

    @classmethod
    def by_id(cls, pk):
        return (
            Request.objects
            .select_related(
                "creator",
                "current_owner",
                "assigned_to",
            )
            .get(pk=pk)
        )

    @classmethod
    def my_requests(cls, user):
        """
        درخواست‌های ثبت شده توسط کاربر
        """

        queryset = (
            Request.objects
            .filter(
                creator=user,
            )
            .select_related(
                "creator",
                "current_owner",
            )
        )

        return cls.order(queryset)

    @classmethod
    def my_requests_count(cls, user):
        """
        تعداد درخواست‌های ثبت شده توسط کاربر
        """

        return (
            Request.objects
            .filter(
                creator=user,
            )
            .count()
        )

    @classmethod
    def owned_requests(cls, user):
        """
        درخواست‌هایی که اکنون نزد کاربر هستند
        """

        queryset = (
            Request.objects
            .filter(
                current_owner=user,
            )
            .select_related(
                "creator",
                "current_owner",
            )
        )

        return cls.order(queryset)

    @classmethod
    def pending_requests(cls):
        """
        درخواست‌های در حال بررسی
        """

        queryset = (
            Request.objects
            .filter(
                status="review",
            )
        )

        return cls.order(queryset)

    @classmethod
    def completed_requests(cls):
        """
        درخواست‌های تکمیل شده
        """

        queryset = (
            Request.objects
            .filter(
                status="done",
            )
        )

        return cls.order(queryset)

    @classmethod
    def statistics(cls):
        """
        آمار درخواست‌ها بر اساس وضعیت
        """

        return (
            Request.objects
            .values("status")
            .annotate(
                total=Count("id")
            )
        )