from django.core.exceptions import PermissionDenied


class RequestPermission:

    @staticmethod
    def can_view(user, request_obj):

        if user.is_superuser:
            return True

        if request_obj.creator == user:
            return True

        if request_obj.current_owner == user:
            return True

        raise PermissionDenied


    @staticmethod
    def can_assign(user, request_obj):

        if user.is_superuser:
            return True

        if request_obj.current_owner == user:
            return True

        raise PermissionDenied