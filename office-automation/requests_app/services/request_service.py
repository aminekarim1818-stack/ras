from django.db import transaction

from workflow.services.workflow_service import WorkflowService

class RequestService:
    """
    سرویس مدیریت درخواست‌ها
    """

    @classmethod
    @transaction.atomic
    def create(
        cls,
        *,
        form,
        creator,
    ):
        """
        ایجاد درخواست جدید
        """

        request_obj = form.save(commit=False)

        request_obj.creator = creator

        request_obj.current_owner = creator

        request_obj.save()

        WorkflowService.create(
            request_obj=request_obj,
            sender=creator,
            receiver=creator,
            action="create",
            status_before="new",
            status_after=request_obj.status,
            description="ثبت درخواست",
            is_current=True,
        )

        return request_obj

    @classmethod
    @transaction.atomic
    def change_status(
        cls,
        *,
        request_obj,
        status,
    ):
        """
        تغییر وضعیت درخواست
        """

        request_obj.status = status

        request_obj.save(
            update_fields=[
                "status",
            ]
        )

        return request_obj

    @classmethod
    @transaction.atomic
    def change_owner(
        cls,
        *,
        request_obj,
        owner,
    ):
        """
        تغییر مسئول درخواست
        """

        request_obj.current_owner = owner

        request_obj.save(
            update_fields=[
                "current_owner",
            ]
        )

        return request_obj