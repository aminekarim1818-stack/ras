class WorkflowStateMachine:

    ALLOWED = {

        "new": {
            "review",
        },

        "review": {
            "approved",
            "rejected",
            "done",
        },

        "approved": {
            "done",
        },

        "done": set(),

        "rejected": set(),
    }

    @classmethod
    def can_change(
        cls,
        old_status,
        new_status,
    ):

        return (
            new_status
            in cls.ALLOWED.get(
                old_status,
                set(),
            )
        )