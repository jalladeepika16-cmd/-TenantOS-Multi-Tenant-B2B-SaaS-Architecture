from django.contrib import admin
from.models import Tenant, TenantMembership
@admin.register(Tenant)
class TenantAdmin(admin.ModelAdmin):
    list_display=('id','name','slug','created_at','is_active')
    list_filter=('is_active',)
    search_fields=('name','slug')
    prepopulated_fields={'slug':('name',)}

# Register your models here.
@admin.register(TenantMembership)
class TenantMembershipAdmin(admin.ModelAdmin):
    list_display=('id','tenant','user','role','created_at')
    list_filter=('role',)
    
