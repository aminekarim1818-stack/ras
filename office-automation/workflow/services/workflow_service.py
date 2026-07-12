from django.db import transaction

from core.services.base_service import BaseService
from workflow.models import Workflow


class WorkflowService(BaseService):
    """
    سرویس مدیریت گردش کار
    """

    @classmethod
    @transaction.atomic
    def create(
        cls,
        *,
        request_obj,
        sender=None,
        receiver=None,
        action="create",
        status_before=None,
        status_after="new",
        description="",
        comment="",
        department=None,
        is_current=True,
    ):
        """
        ایجاد رکورد جدید گردش کار
        """

        if status_before is None:
            status_before = request_obj.status

        if is_current:
            cls.close_current(request_obj)

        return Workflow.objects.create(
            request=request_obj,
            sender=sender,
            receiver=receiver,
            action=action,
            status_before=status_before,
            status_after=status_after,
            description=description,
            comment=comment,
            department=department,
            is_current=is_current,
        )

    @classmethod
    def get_current(cls, request_obj):
        """
        گردش کار فعال
        """

        return (
            Workflow.objects
            .filter(
                request=request_obj,
                is_current=True,
            )
            .first()
        )

    @classmethod
    @transaction.atomic
    def close_current(cls, request_obj):
        """
        بستن گردش کار جاری
        """

        Workflow.objects.filter(
            request=request_obj,
            is_current=True,
        ).update(
            is_current=False,
        )

    @classmethod
    def history(cls, request_obj):
        """
        تاریخچه گردش کار
        """

        return (
            Workflow.objects
            .filter(
                request=request_obj,
            )
            .select_related(
                "sender",
                "receiver",
                "department",
            )
            .order_by("-created_at")
        )

    @classmethod
    def last_receiver(cls, request_obj):
        """
        آخرین دریافت‌کننده
        """

        workflow = (
            Workflow.objects
            .filter(
                request=request_obj,
                receiver__isnull=False,
            )
            .order_by("-created_at")
            .first()
        )

        if workflow:
            return workflow.receiver

        return None

    @classmethod
    def mark_as_read(cls, workflow):
        """
        علامت‌گذاری به عنوان خوانده شده
        """

        workflow.is_read = True

        workflow.save(
            update_fields=[
                "is_read",
            ]
        )