from django import forms
from .models import Transaction, Budget

# 1. The Transaction Form
class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['category', 'amount', 'description', 'date']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control'}),
            'description': forms.TextInput(attrs={'class': 'form-control'}),
        }

# 2. The Budget Form (This is the new part!)
class BudgetForm(forms.ModelForm):
    class Meta:
        model = Budget
        fields = ['limit_amount']
        widgets = {
            'limit_amount': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter monthly limit (e.g. 5000)'}),
        }