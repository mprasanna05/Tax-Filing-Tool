from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Main page
    path('dashboard/', views.tax_dashboard, name='tax_dashboard'),  # Tax filing page (previously 'file_tax')
    path('summary/', views.tax_summary, name='tax_summary'),  # Tax summary page
]

