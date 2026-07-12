class BaseSelector:
    """
    کلاس پایه تمام Selectorها
    """

    default_ordering = "-created_at"

    @classmethod
    def order(cls, queryset):
        """
        مرتب‌سازی پیش‌فرض
        """
        return queryset.order_by(cls.default_ordering)