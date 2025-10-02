from django.db import models
from django.contrib.auth.models import User

class TaxProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    annual_income = models.DecimalField(max_digits=12, decimal_places=2)
    deductions = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    tax_paid = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def calculate_tax(self):
        taxable_income = max(0, self.annual_income - self.deductions)
        if taxable_income <= 50000:
            return 0
        elif taxable_income <= 100000:
            return 0.1 * (taxable_income - 50000)
        else:
            return 5000 + 0.2 * (taxable_income - 100000)

    def __str__(self):
        return self.user.username

# Create your models here.
