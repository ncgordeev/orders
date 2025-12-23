from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User

from .forms import OrderAdminForm
from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    form = OrderAdminForm
    list_display = [
        "number",
        "name",
        "user",
        "status",
        "volume_type",
        "created_at",
        "ready_at",
    ]
    list_filter = ["status", "volume_type", "created_at"]
    search_fields = [
        "number",
        "name",
        "user__username",
        "user__first_name",
        "user__last_name",
    ]
    readonly_fields = ["number", "created_at", "ready_at"]
    list_per_page = 20

    fieldsets = (
        ("Основная информация", {"fields": ("number", "user", "name", "status")}),
        (
            "Детали заказа",
            {"fields": ("volume_type", "description", "document", "quantity")},
        ),
        ("Даты", {"fields": ("created_at", "ready_at")}),
    )


admin.site.unregister(User)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = [
        "username",
        "email",
        "first_name",
        "last_name",
        "is_staff",
        "orders_count",
    ]

    @admin.display(description="Заказов")
    def orders_count(self, obj):
        return obj.orders.count()
