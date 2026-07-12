from django.db import transaction


class BaseService:
    """
    کلاس پایه تمام Serviceها
    """

    @classmethod
    @transaction.atomic
    def atomic(cls, func):
        """
        برای متدهایی که نیاز به Transaction دارند.
        """
        return transaction.atomic(func)