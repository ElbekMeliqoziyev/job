from django.contrib import admin

from .models import Company, Employees, User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ['name', 'address']
    list_filter = ['address']
    search_fields = ['name']

@admin.register(Employees)
class EmployeesAdmin(admin.ModelAdmin):
    list_display = ['fullname', 'position']
    list_filter = ['position']
    search_fields = ['fullname','position']

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display=['username','phone','is_superuser']
    list_filter=['is_superuser']
    
    fieldsets = (
        (None, {"fields": ("username", "password")}),
        (("Personal info"), {"fields": ("phone", "address", "email")}),
        (
            ("Permissions"),
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                ),
            },
        ),
        (("Important dates"), {"fields": ("last_login")}),
    )
    
    add_fieldsets = (
        (("Personal info"), {"fields": ("phone", "address", "email")}),
        (
            ("Permissions"),
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                ),
            },
        ),
        (("Important dates"), {"fields": ("last_login")}),
    )
