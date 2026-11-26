from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Donation, User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Role", {"fields": ("role", "phone")}),)
    list_display = ("username", "role", "email", "is_active")


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ("food_name", "donor", "volunteer", "status", "created_at")
    list_filter = ("status",)
