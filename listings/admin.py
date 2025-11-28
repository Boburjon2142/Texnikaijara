from django.contrib import admin
from django.contrib.admin import AdminSite
from django.contrib.auth.models import User, Group
from django.contrib.auth.admin import UserAdmin, GroupAdmin
from .models import Listing, UnavailableDate


class RestrictedAdminSite(AdminSite):
    site_header = "Texnika Ijara Admin"
    site_title = "Texnika Ijara Admin"
    index_title = "Admin boshqaruvi"

    def has_permission(self, request):
        # Faqat superuserlar admin panelga kira oladi
        return bool(request.user.is_active and request.user.is_superuser)


admin_site = RestrictedAdminSite(name="restricted_admin")


class UnavailableDateInline(admin.TabularInline):
    model = UnavailableDate
    extra = 1


class ListingAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "hourly_rate", "owner_name", "created_at")
    list_filter = ("category",)
    search_fields = ("title", "description", "owner_name", "location")
    inlines = [UnavailableDateInline]


class UnavailableDateAdmin(admin.ModelAdmin):
    list_display = ("listing", "date")
    list_filter = ("date",)


admin_site.register(Listing, ListingAdmin)
admin_site.register(UnavailableDate, UnavailableDateAdmin)
admin_site.register(User, UserAdmin)
admin_site.register(Group, GroupAdmin)
