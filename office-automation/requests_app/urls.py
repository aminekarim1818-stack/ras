from django.urls import path
from . import views

urlpatterns = [

    path(
        "new/",
        views.request_create,
        name="request_create"
    ),

    path(
        "my/",
        views.my_requests,
        name="my_requests"
    ),
    path(
        "<int:pk>/",
        views.request_detail,
        name="request_detail",
    ),
    
    path(
        "<int:pk>/",
        views.request_detail,
        name="request_detail",
    ),

]