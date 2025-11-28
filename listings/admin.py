from django.contrib import admin
from .models import Listing, UnavailableDate


class UnavailableDateInline(admin.TabularInline):
    model = UnavailableDate
    extra = 1


@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "hourly_rate", "owner_name", "created_at")
    list_filter = ("category",)
    search_fields = ("title", "description", "owner_name", "location")
    inlines = [UnavailableDateInline]


@admin.register(UnavailableDate)
class UnavailableDateAdmin(admin.ModelAdmin):
    list_display = ("listing", "date")
    list_filter = ("date",)
