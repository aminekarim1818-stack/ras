from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from accounts.selectors.dashboard_selector import DashboardSelector


@login_required
def dashboard(request):

    context = DashboardSelector.data(
        request.user,
    )

    return render(
        request,
        "dashboard/index.html",
        context,
    )