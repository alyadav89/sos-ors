from django.contrib import admin

from apps.role.models import Role


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "is_active", "created_at", "updated_at"]
    search_fields = ["name", "description"]
    list_filter = ["is_active"]