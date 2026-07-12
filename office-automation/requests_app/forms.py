from django import forms

from .models import Request


class RequestForm(forms.ModelForm):

    class Meta:

        model = Request

        fields = [
            "title",
            "customer",
            "body",
        ]

        widgets = {

            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "عنوان درخواست"
                }
            ),

            "customer": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "نام سفارش دهنده"
                }
            ),

            "body": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 6,
                    "placeholder": "متن درخواست"
                }
            ),

        }