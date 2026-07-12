from django.urls import path

from . import views

urlpatterns = [

    path(
        "",
        views.notification_list,
        name="notification_list",
    ),

    path(
        "read/<int:pk>/",
        views.notification_redirect,
        name="notification_redirect",
    ),

    path(
        "read-all/",
        views.read_all_notifications,
        name="read_all_notifications",
    ),
]