from django import template

from core.choices import (
    RequestPriority,
    RequestStatus,
)

register = template.Library()


@register.filter
def status_badge(status):
    """
    کلاس رنگ وضعیت
    """

    return {
        RequestStatus.NEW: "text-bg-primary",

        RequestStatus.REVIEW: "text-bg-warning",

        RequestStatus.DONE: "text-bg-success",

        RequestStatus.REJECTED: "text-bg-danger",

    }.get(status, "text-bg-secondary")


@register.filter
def priority_badge(priority):
    """
    کلاس رنگ اولویت
    """

    return {
        RequestPriority.NORMAL: "text-bg-success",

        RequestPriority.IMPORTANT: "text-bg-warning",

        RequestPriority.URGENT: "text-bg-danger",

    }.get(priority, "text-bg-secondary")