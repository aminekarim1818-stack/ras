from django.db.models import Count

from audit.models import AuditLog
from notifications.models import Notification
from requests_app.models import Request
from workflow.models import Workflow

from core.choices import RequestStatus


class DashboardSelector:
    """
    تامین داده‌های داشبورد
    """

    @staticmethod
    def data(user):

        requests = Request.objects.filter(
            creator=user,
        )

        owned = Request.objects.filter(
            current_owner=user,
        )

        notifications = Notification.objects.filter(
            receiver=user,
        )

        return {

            # ---------- آمار ----------

            "request_count": requests.count(),

            "owned_count": owned.count(),

            "pending_count": owned.filter(
                status=RequestStatus.REVIEW,
            ).count(),

            "completed_count": requests.filter(
                status=RequestStatus.DONE,
            ).count(),

            "notification_count": notifications.filter(
                is_read=False,
            ).count(),

            "workflow_count": Workflow.objects.filter(
                receiver=user,
                is_current=True,
            ).count(),

            # ---------- لیست‌ها ----------

            "latest_requests": requests.select_related(
                "current_owner",
            ).order_by(
                "-created_at",
            )[:10],

            "latest_notifications": notifications.order_by(
                "-created_at",
            )[:8],

            "latest_workflows": Workflow.objects.select_related(
                "sender",
                "receiver",
                "request",
            ).filter(
                receiver=user,
            ).order_by(
                "-created_at",
            )[:10],

            "latest_audits": AuditLog.objects.filter(
                user=user,
            ).order_by(
                "-created_at",
            )[:10],

            # ---------- نمودار ----------

            "status_statistics": (
                Request.objects
                .values("status")
                .annotate(total=Count("id"))
            ),

            "priority_statistics": (
                Request.objects
                .values("priority")
                .annotate(total=Count("id"))
            ),

        }