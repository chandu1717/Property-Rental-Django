from django.contrib.auth.models import User
from rentals.models import Owner, Property, Tenant, RentalRecord
from datetime import date

# Create owner user
owner_user, created = User.objects.get_or_create(username='owner1', email='owner@example.com')
if created:
    owner_user.set_password('password')
    owner_user.save()
owner, created = Owner.objects.get_or_create(user=owner_user)

# Create property
property1, created = Property.objects.get_or_create(
    owner=owner,
    name='Test Property',
    address='123 Test St'
)

# Create tenant user
tenant_user, created = User.objects.get_or_create(username='tenant1', email='tenant@example.com')
if created:
    tenant_user.set_password('password')
    tenant_user.save()
tenant, created = Tenant.objects.get_or_create(user=tenant_user, phone='123-456-7890')

# Create rental
rental, created = RentalRecord.objects.get_or_create(
    tenant=tenant,
    property=property1,
    rent=1000,
    start_date=date(2024, 1, 1)
)

print('Test data created successfully:')
print(f'Owner: {owner}')
print(f'Property: {property1}')
print(f'Tenant: {tenant}')
print(f'Rental: {rental}')
