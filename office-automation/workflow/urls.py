from django.urls import path

from . import views

urlpatterns = [

    path(
        "<int:pk>/forward/",
        views.forward_request,
        name="forward_request",
    ),

    path(
        "<int:pk>/approve/",
        views.approve_request,
        name="approve_request",
    ),

    path(
        "<int:pk>/reject/",
        views.reject_request,
        name="reject_request",
    ),

    path(
        "<int:pk>/return/",
        views.return_request,
        name="return_request",
    ),

    path(
        "<int:pk>/complete/",
        views.complete_request,
        name="complete_request",
    ),
]