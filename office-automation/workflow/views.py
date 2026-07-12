from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from requests_app.models import Request
from workflow.permissions.request_permission import RequestPermission
from workflow.services.workflow_action_service import WorkflowActionService
from .forms import ForwardForm


@login_required
def forward_request(request, pk):
    request_obj = get_object_or_404(Request, pk=pk)
    RequestPermission.can_assign(request.user, request_obj)

    if request.method == "POST":
        form = ForwardForm(request.POST)
        if form.is_valid():
            receiver = form.cleaned_data["receiver"]
            department = form.cleaned_data["department"]
            description = form.cleaned_data["description"]

            if receiver is None:
                messages.error(request, "لطفاً کاربر مقصد را انتخاب کنید.")
            else:
                WorkflowActionService.forward(
                    request_obj=request_obj,
                    sender=request.user,
                    receiver=receiver,
                    department=department,
                    description=description,
                    ip=request.META.get("REMOTE_ADDR"),
                )
                messages.success(request, "درخواست با موفقیت ارجاع شد.")
                return redirect("request_detail", pk=request_obj.pk)
    else:
        form = ForwardForm()

    return render(
        request,
        "workflow/forward_form.html",
        {"request_obj": request_obj, "form": form},
    )


@login_required
def approve_request(request, pk):
    request_obj = get_object_or_404(Request, pk=pk)
    WorkflowActionService.approve(
        request_obj=request_obj,
        user=request.user,
        ip=request.META.get("REMOTE_ADDR"),
    )
    messages.success(request, "درخواست تأیید شد.")
    return redirect("request_detail", pk=request_obj.pk)


@login_required
def reject_request(request, pk):
    request_obj = get_object_or_404(Request, pk=pk)
    WorkflowActionService.reject(
        request_obj=request_obj,
        user=request.user,
        ip=request.META.get("REMOTE_ADDR"),
    )
    messages.success(request, "درخواست رد شد.")
    return redirect("request_detail", pk=request_obj.pk)


@login_required
def return_request(request, pk):
    request_obj = get_object_or_404(Request, pk=pk)
    WorkflowActionService.return_request(
        request_obj=request_obj,
        user=request.user,
        ip=request.META.get("REMOTE_ADDR"),
    )
    messages.success(request, "درخواست برگشت داده شد.")
    return redirect("request_detail", pk=request_obj.pk)


@login_required
def complete_request(request, pk):
    request_obj = get_object_or_404(Request, pk=pk)
    WorkflowActionService.complete(
        request_obj=request_obj,
        user=request.user,
        ip=request.META.get("REMOTE_ADDR"),
    )
    messages.success(request, "درخواست تکمیل شد.")
    return redirect("request_detail", pk=request_obj.pk)
