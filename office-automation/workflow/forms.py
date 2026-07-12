from django import forms
from django.contrib.auth.models import User
from departments.models import Department

class ForwardForm(forms.Form):

    receiver = forms.ModelChoiceField(

        queryset=User.objects.all(),

        required=False,

        label="ارجاع به کاربر",

        widget=forms.Select(
            attrs={
                "class": "form-select"
            }
        )

    )

    department = forms.ModelChoiceField(

        queryset=Department.objects.all(),

        required=False,

        label="ارجاع به واحد",

        widget=forms.Select(
            attrs={
                "class": "form-select"
            }
        )

    )

    description = forms.CharField(

        required=False,

        label="توضیحات",

        widget=forms.Textarea(
            attrs={
                "class": "form-control",
                "rows":4
            }
        )

    )