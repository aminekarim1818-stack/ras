from audit.models import AuditLog


class AuditService:

    @staticmethod
    def log(

        user,

        action,

        obj,

        description="",

        ip=None,

    ):

        AuditLog.objects.create(

            user=user,

            action=action,

            model_name=obj.__class__.__name__,

            object_id=obj.pk,

            description=description,

            ip_address=ip,

        )