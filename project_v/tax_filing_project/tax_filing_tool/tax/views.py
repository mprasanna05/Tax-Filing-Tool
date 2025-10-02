from django.shortcuts import render, redirect
from .models import TaxProfile
from .forms import TaxProfileForm
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse

@login_required
def tax_dashboard(request):
    tax_profile, _ = TaxProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = TaxProfileForm(request.POST, instance=tax_profile)
        if form.is_valid():
            form.save()
            return redirect('tax_summary')
    else:
        form = TaxProfileForm(instance=tax_profile)

    return render(request, 'tax/tax_dashboard.html', {'form': form})

@login_required
def tax_summary(request):
    tax_profile = TaxProfile.objects.get(user=request.user)
    calculated_tax = tax_profile.calculate_tax()
    tax_balance = calculated_tax - tax_profile.tax_paid

    return render(request, 'tax/tax_summary.html', {
        'tax_profile': tax_profile,
        'calculated_tax': calculated_tax,
        'tax_balance': tax_balance
    })
# Create your views here.

def home(request):
    return HttpResponse("Welcome to the Tax Filing Tool!")
