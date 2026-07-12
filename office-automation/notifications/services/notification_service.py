from django.urls import reverse

from notifications.models import Notification


class NotificationService:
    """
    سرویس مرکزی مدیریت اعلان‌ها
    """

    @staticmethod
    def _create(
        receiver,
        title,
        body="",
        url="",
    ):
        return Notification.objects.create(
            receiver=receiver,
            title=title,
            body=body,
            url=url,
        )

    @classmethod
    def request_created(cls, request_obj):

        cls._create(
            receiver=request_obj.creator,
            title="درخواست ثبت شد",
            body=f"درخواست {request_obj.tracking_code} با موفقیت ثبت شد.",
            url=reverse(
                "request_detail",
                kwargs={"pk": request_obj.pk},
            ),
        )

    @classmethod
    def request_assigned(
        cls,
        request_obj,
        sender,
        receiver,
    ):

        cls._create(
            receiver=receiver,
            title="درخواست جدید",
            body=(
                f"{sender.get_full_name() or sender.username}"
                f" درخواست {request_obj.tracking_code}"
                f" را به شما ارجاع داد."
            ),
            url=reverse(
                "request_detail",
                kwargs={"pk": request_obj.pk},
            ),
        )

    @classmethod
    def request_forwarded(
        cls,
        request_obj,
        sender,
        receiver,
    ):

        cls._create(
            receiver=receiver,
            title="ارجاع جدید",
            body=(
                f"درخواست {request_obj.tracking_code}"
                " برای بررسی به شما ارجاع شد."
            ),
            url=reverse(
                "request_detail",
                kwargs={"pk":request_obj.pk},
            ),
        )

    @classmethod
    def request_completed(
        cls,
        request_obj,
    ):

        cls._create(
            receiver=request_obj.creator,
            title="درخواست تکمیل شد",
            body=f"درخواست {request_obj.tracking_code} تکمیل گردید.",
            url=reverse(
                "request_detail",
                kwargs={"pk":request_obj.pk},
            ),
        )

    @classmethod
    def request_rejected(
        cls,
        request_obj,
    ):

        cls._create(
            receiver=request_obj.creator,
            title="درخواست رد شد",
            body=f"درخواست {request_obj.tracking_code} رد شد.",
            url=reverse(
                "request_detail",
                kwargs={"pk":request_obj.pk},
            ),
        )

    @classmethod
    def attachment_uploaded(
        cls,
        request_obj,
        uploader,
    ):

        if request_obj.current_owner == uploader:
            return

        cls._create(
            receiver=request_obj.current_owner,
            title="پیوست جدید",
            body=(
                f"{uploader.get_full_name() or uploader.username}"
                " فایل جدیدی به درخواست اضافه کرد."
            ),
            url=reverse(
                "request_detail",
                kwargs={"pk":request_obj.pk},
            ),
        )