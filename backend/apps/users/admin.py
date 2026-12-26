from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .models import User, UserRole

class UserRoleInline(admin.TabularInline):
    model = UserRole
    extra = 1


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    list_display = ['username', 'first_name', 'last_name', 'restaurant', 'is_active']
    list_filter = ['restaurant', 'is_active']
    fieldsets = DjangoUserAdmin.fieldsets + (('Cenara', {'fields': ['restaurant']}),)
    inlines = [UserRoleInline]