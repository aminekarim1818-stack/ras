class PermissionService:

    @staticmethod
    def has_permission(
        user,
        permission_code,
    ):

        if user.is_superuser:
            return True

        employee = getattr(
            user,
            "employee",
            None,
        )

        if employee is None:

            return False

        if employee.role is None:

            return False

        return employee.role.permissions.filter(

            code=permission_code

        ).exists()