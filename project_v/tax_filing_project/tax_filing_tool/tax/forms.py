from django import forms
from .models import TaxProfile

class TaxProfileForm(forms.ModelForm):
    class Meta:
        model = TaxProfile
        fields = ['annual_income', 'deductions', 'tax_paid']
