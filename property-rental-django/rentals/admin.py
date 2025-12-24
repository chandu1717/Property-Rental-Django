from django.contrib import admin
from .models import Owner, Property, Tenant, RentalRecord

admin.site.register(Owner)
admin.site.register(Property)
admin.site.register(Tenant)
admin.site.register(RentalRecord)
