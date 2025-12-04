from django import forms
from expense_app.models import Expense

class ExpenseForm(forms.ModelForm):

    class Meta:

        model = Expense

        fields = ["category","title","amount","payment_date"]

        widgets = {
            "category": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter Category"
            }),
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter Title"
            }),
            "amount": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Enter Amount"
            }),
            "payment_date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),
        }