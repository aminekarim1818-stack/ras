from django.core.exceptions import ValidationError
from django.db import transaction

from audit.services import AuditService
from notifications.services.notification_service import NotificationService
from workflow.services.workflow_service import WorkflowService


class WorkflowActionService:
    """
    سرویس عملیات گردش کار

    تمام عملیات مربوط به گردش درخواست باید فقط از این کلاس انجام شود.
    """

    @classmethod
    @transaction.atomic
    def _change_state(
        cls,
        *,
        request_obj,
        sender,
        receiver,
        action,
        new_status,
        description="",
        department=None,
        ip=None,
    ):
        """
        متد عمومی تغییر وضعیت درخواست
        """

        if sender == receiver:
            raise ValidationError(
                "ارجاع به همان کاربر مجاز نیست."
            )

        old_status = request_obj.status

        request_obj.current_owner = receiver
        request_obj.status = new_status

        request_obj.save(
            update_fields=[
                "current_owner",
                "status",
            ]
        )

        WorkflowService.create(

            request_obj=request_obj,

            sender=sender,

            receiver=receiver,

            action=action,

            status_before=old_status,

            status_after=new_status,

            description=description,

            department=department,

            is_current=True,
        )

        AuditService.log(

            user=sender,

            action=action,

            obj=request_obj,

            description=description
            or f"{action} request",

            ip=ip,
        )

        return request_obj

    @classmethod
    @transaction.atomic
    def forward(
        cls,
        *,
        request_obj,
        sender,
        receiver,
        department=None,
        description="",
        ip=None,
    ):
        """
        ارجاع درخواست
        """

        cls._change_state(

            request_obj=request_obj,

            sender=sender,

            receiver=receiver,

            action="forward",

            new_status="review",

            description=description,

            department=department,

            ip=ip,
        )

        NotificationService.request_forwarded(

            request_obj=request_obj,

            sender=sender,

            receiver=receiver,

        )

        return request_obj

    @classmethod
    @transaction.atomic
    def approve(
        cls,
        *,
        request_obj,
        user,
        description="",
        ip=None,
    ):
        """
        تایید درخواست
        """

        cls._change_state(

            request_obj=request_obj,

            sender=user,

            receiver=request_obj.creator,

            action="approve",

            new_status="done",

            description=description,

            ip=ip,
        )

        NotificationService.request_completed(
            request_obj
        )

        return request_obj

    @classmethod
    @transaction.atomic
    def reject(
        cls,
        *,
        request_obj,
        user,
        description="",
        ip=None,
    ):
        """
        رد درخواست
        """

        cls._change_state(

            request_obj=request_obj,

            sender=user,

            receiver=request_obj.creator,

            action="reject",

            new_status="rejected",

            description=description,

            ip=ip,
        )

        NotificationService.request_rejected(
            request_obj
        )

        return request_obj

    @classmethod
    @transaction.atomic
    def complete(
        cls,
        *,
        request_obj,
        user,
        description="",
        ip=None,
    ):
        """
        پایان درخواست
        """

        cls._change_state(

            request_obj=request_obj,

            sender=user,

            receiver=request_obj.creator,

            action="complete",

            new_status="done",

            description=description,

            ip=ip,
        )

        NotificationService.request_completed(
            request_obj
        )

        return request_obj

    @classmethod
    @transaction.atomic
    def return_request(
        cls,
        *,
        request_obj,
        user,
        description="",
        ip=None,
    ):
        """
        برگشت درخواست به آخرین مسئول
        """

        receiver = WorkflowService.last_receiver(
            request_obj
        )

        if receiver is None:

            raise ValidationError(
                "گیرنده قبلی برای بازگشت وجود ندارد."
            )

        cls._change_state(

            request_obj=request_obj,

            sender=user,

            receiver=receiver,

            action="return",

            new_status="review",

            description=description,

            ip=ip,
        )

        NotificationService.request_forwarded(

            request_obj=request_obj,

            sender=user,

            receiver=receiver,

        )

        return request_obj