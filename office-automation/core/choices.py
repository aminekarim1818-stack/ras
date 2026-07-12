from django.db import models


class RequestPriority(models.TextChoices):
    """
    اولویت درخواست
    """

    LOW = "low", "کم"
    NORMAL = "normal", "عادی"
    HIGH = "high", "زیاد"
    URGENT = "urgent", "فوری"


class RequestStatus(models.TextChoices):
    """
    وضعیت درخواست
    """

    NEW = "new", "جدید"

    REVIEW = "review", "در حال بررسی"

    DONE = "done", "انجام شده"

    REJECTED = "rejected", "رد شده"


class WorkflowAction(models.TextChoices):
    """
    عملیات گردش کار
    """

    CREATE = "create", "ثبت درخواست"

    ASSIGN = "assign", "ارجاع"

    FORWARD = "forward", "ارسال"

    RETURN = "return", "برگشت"

    APPROVE = "approve", "تأیید"

    REJECT = "reject", "رد"

    COMPLETE = "complete", "اتمام"

    COMMENT = "comment", "ثبت توضیح"

    ATTACHMENT = "attachment", "افزودن پیوست"


class NotificationType(models.TextChoices):
    """
    نوع اعلان
    """

    INFO = "info", "اطلاع رسانی"

    SUCCESS = "success", "موفق"

    WARNING = "warning", "هشدار"

    ERROR = "error", "خطا"


class AuditAction(models.TextChoices):
    """
    عملیات ثبت شده در لاگ
    """

    LOGIN = "login", "ورود"

    LOGOUT = "logout", "خروج"

    CREATE = "create", "ایجاد"

    UPDATE = "update", "ویرایش"

    DELETE = "delete", "حذف"

    ASSIGN = "assign", "ارجاع"

    FORWARD = "forward", "ارسال"

    APPROVE = "approve", "تأیید"

    REJECT = "reject", "رد"

    COMPLETE = "complete", "اتمام"

    UPLOAD = "upload", "بارگذاری فایل"

    DOWNLOAD = "download", "دریافت فایل"

    PRINT = "print", "چاپ"

    EXPORT = "export", "خروجی"

    VIEW = "view", "مشاهده"