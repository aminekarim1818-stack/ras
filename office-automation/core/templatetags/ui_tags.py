from django import template

from core.choices import (
    RequestPriority,
    RequestStatus,
    WorkflowAction,
)

register = template.Library()


# ==========================================================
# Request Status
# ==========================================================

@register.filter
def status_badge(status):
    """
    کلاس Bootstrap/AdminLTE برای وضعیت درخواست
    """

    mapping = {
        RequestStatus.NEW: "text-bg-primary",
        RequestStatus.REVIEW: "text-bg-warning",
        RequestStatus.DONE: "text-bg-success",
        RequestStatus.REJECTED: "text-bg-danger",
    }

    return mapping.get(
        status,
        "text-bg-secondary",
    )


@register.filter
def status_icon(status):
    """
    آیکون وضعیت درخواست
    """

    mapping = {
        RequestStatus.NEW: "bi-plus-circle",
        RequestStatus.REVIEW: "bi-hourglass-split",
        RequestStatus.DONE: "bi-check-circle",
        RequestStatus.REJECTED: "bi-x-circle",
    }

    return mapping.get(
        status,
        "bi-circle",
    )


# ==========================================================
# Request Priority
# ==========================================================

@register.filter
def priority_badge(priority):
    """
    کلاس Bootstrap/AdminLTE برای اولویت
    """

    mapping = {
        RequestPriority.NORMAL: "text-bg-success",
        RequestPriority.IMPORTANT: "text-bg-warning",
        RequestPriority.URGENT: "text-bg-danger",
    }

    return mapping.get(
        priority,
        "text-bg-secondary",
    )


@register.filter
def priority_icon(priority):
    """
    آیکون اولویت درخواست
    """

    mapping = {
        RequestPriority.NORMAL: "bi-flag",
        RequestPriority.IMPORTANT: "bi-exclamation-circle",
        RequestPriority.URGENT: "bi-exclamation-triangle-fill",
    }

    return mapping.get(
        priority,
        "bi-circle",
    )


# ==========================================================
# Workflow Action
# ==========================================================

@register.filter
def workflow_badge(action):
    """
    کلاس Bootstrap/AdminLTE برای عملیات گردش کار
    """

    mapping = {
        WorkflowAction.CREATE: "text-bg-primary",
        WorkflowAction.FORWARD: "text-bg-info",
        WorkflowAction.APPROVE: "text-bg-success",
        WorkflowAction.REJECT: "text-bg-danger",
        WorkflowAction.RETURN: "text-bg-warning",
        WorkflowAction.COMPLETE: "text-bg-secondary",
    }

    return mapping.get(
        action,
        "text-bg-dark",
    )


@register.filter
def workflow_icon(action):
    """
    آیکون عملیات گردش کار
    """

    mapping = {
        WorkflowAction.CREATE: "bi-file-earmark-plus",
        WorkflowAction.FORWARD: "bi-arrow-left-right",
        WorkflowAction.APPROVE: "bi-check-circle",
        WorkflowAction.REJECT: "bi-x-circle",
        WorkflowAction.RETURN: "bi-arrow-return-left",
        WorkflowAction.COMPLETE: "bi-flag",
    }

    return mapping.get(
        action,
        "bi-circle",
    )


# ==========================================================
# Boolean Badge
# ==========================================================

@register.filter
def boolean_badge(value):
    """
    رنگ نمایش مقادیر True/False
    """

    return "text-bg-success" if value else "text-bg-danger"


@register.filter
def boolean_text(value):
    """
    متن فارسی مقادیر منطقی
    """

    return "بله" if value else "خیر"


# ==========================================================
# File Icon
# ==========================================================

@register.filter
def file_icon(filename):
    """
    آیکون فایل بر اساس پسوند
    """

    if not filename:
        return "bi-file-earmark"

    extension = filename.split(".")[-1].lower()

    mapping = {
        "pdf": "bi-file-earmark-pdf",
        "doc": "bi-file-earmark-word",
        "docx": "bi-file-earmark-word",
        "xls": "bi-file-earmark-excel",
        "xlsx": "bi-file-earmark-excel",
        "ppt": "bi-file-earmark-ppt",
        "pptx": "bi-file-earmark-ppt",
        "zip": "bi-file-earmark-zip",
        "rar": "bi-file-earmark-zip",
        "jpg": "bi-file-earmark-image",
        "jpeg": "bi-file-earmark-image",
        "png": "bi-file-earmark-image",
        "gif": "bi-file-earmark-image",
        "svg": "bi-file-earmark-image",
        "txt": "bi-file-earmark-text",
    }

    return mapping.get(
        extension,
        "bi-file-earmark",
    )