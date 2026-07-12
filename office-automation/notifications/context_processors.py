from notifications.models import Notification


def notifications(request):

    if not request.user.is_authenticated:

        return {}

    qs = Notification.objects.filter(
        receiver=request.user,
    )

    return {

        "unread_notifications": qs.filter(
            is_read=False,
        ).count(),

        "latest_notifications": qs.order_by(
            "-created_at",
        )[:5],

    }