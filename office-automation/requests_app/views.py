from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from workflow.models import Workflow
from .forms import RequestForm
from workflow.permissions.request_permission import RequestPermission
from attachments.forms import AttachmentForm
from audit.services import AuditService
from requests_app.services.request_service import RequestService
from requests_app.selectors.request_selector import RequestSelector

@login_required
def request_create(request):
    """
    ثبت درخواست جدید
    """

    if request.method == "POST":

        form = RequestForm(request.POST)

        if form.is_valid():

            RequestService.create(
                form=form,
                creator=request.user,
            )

            messages.success(
                request,
                "درخواست با موفقیت ثبت شد."
            )

            return redirect(
                "my_requests"
            )

        messages.error(
            request,
            "اطلاعات فرم صحیح نیست."
        )

    else:

        form = RequestForm()

    return render(
        request,
        "requests_app/request_form.html",
        {
            "form": form,
        },
    )
    
@login_required
def my_requests(request):
    """
    درخواست‌های ثبت شده توسط کاربر
    """

    context = {

        "requests": RequestSelector.my_requests(
            request.user
        ),

    }

    return render(
        request,
        "requests_app/my_requests.html",
        context,
    )
    
@login_required
def request_detail(request, pk):

    request_obj = RequestSelector.by_id(pk)
    
    RequestPermission.can_view(
        request.user,
        request_obj,
    )
    
    attachments = request_obj.attachments.all()
        
    timeline = (
        Workflow.objects
        .filter(request=request_obj)
        .select_related(
            "sender",
            "receiver",
        )
        .order_by("-created_at")
    )
    
    if request.method == "POST":

        form = AttachmentForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            attachment = form.save(commit=False)
            attachment.request = request_obj
            attachment.uploaded_by = request.user
            attachment.save()
            
            AuditService.log(
                user=request.user,
                action="upload",
                obj=attachment,
                description="بارگذاری فایل",
                ip=request.META.get("REMOTE_ADDR"),
            )
            
            messages.success(
                request,
                "فایل با موفقیت بارگذاری شد."
            )
            
            return redirect(
                "request_detail",
                pk=request_obj.pk
            )

        else:
            messages.error(
                request,
                "فایل انتخاب شده معتبر نیست."
            )

    else:
        form = AttachmentForm()
        
    context = {
        "request_obj": request_obj,
        "attachments": attachments,
        "form": form,
        "timeline": timeline,
    }

    return render(
        request,
        "requests_app/request_detail.html",
        context
    )