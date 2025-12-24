from django.shortcuts import render, redirect
from .models import RentalRecord, Tenant, Property, Owner
from .forms import RentalForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LogoutView

def home(request):
    properties = Property.objects.all()
    return render(request, 'index.html', {'properties': properties})

@login_required
def tenant_dashboard(request):
    tenant, created = Tenant.objects.get_or_create(user=request.user, defaults={'phone': '000-000-0000'})
    records = RentalRecord.objects.filter(tenant=tenant)
    return render(request, 'tenant/dashboard.html', {'records': records})

@login_required
def add_rental(request):
    tenant, created = Tenant.objects.get_or_create(user=request.user, defaults={'phone': '000-000-0000'})
    form = RentalForm(request.POST or None)
    if form.is_valid():
        rental = form.save(commit=False)
        rental.tenant = tenant
        rental.save()
        return redirect('tenant_dashboard')
    return render(request, 'tenant/form.html', {'form': form})

@login_required
def owner_dashboard(request):
    owner, created = Owner.objects.get_or_create(user=request.user)
    properties = Property.objects.filter(owner=owner)
    records = RentalRecord.objects.filter(property__in=properties)
    return render(request, 'owner/dashboard.html', {'properties': properties, 'records': records})

def properties(request):
    properties = Property.objects.all()
    return render(request, 'properties.html', {'properties': properties})

def property_single(request, pk):
    property = Property.objects.get(pk=pk)
    return render(request, 'property-single.html', {'property': property})

def services(request):
    return render(request, 'services.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')
