from __future__ import annotations

from django.db.models import Q
from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .forms import ListingForm
from .models import Listing, UnavailableDate


def listing_list(request):
    query = request.GET.get("q", "").strip()
    listings = Listing.objects.all()
    if query:
        listings = listings.filter(
            Q(title__icontains=query)
            | Q(description__icontains=query)
            | Q(location__icontains=query)
        )
    return render(
        request,
        "listings/list.html",
        {"listings": listings, "query": query},
    )


def how_it_works(request):
    steps = [
        {
            "title": "E'lon qo'shish",
            "desc": "Superuser jihozni nomi, narxi, joylashuvi va rasmlari bilan e'lon qiladi. Band kunlarni admin orqali bloklaydi.",
            "icon": "🛠️",
        },
        {
            "title": "Ko'rish va tanlash",
            "desc": "Mijozlar jihozlarni ko'rib chiqadi, rasm va tafsilotlarni ko'radi, kalendardan band kunlarni ko'radi.",
            "icon": "🔍",
        },
        {
            "title": "Bog'lanish",
            "desc": "Bo'sh kun tanlanadi va egasi bilan telefon/email orqali bog'laniladi. Tasdiqlangach jihoz ijaraga olinadi.",
            "icon": "🤝",
        },
    ]
    return render(request, "how_it_works.html", {"steps": steps})


def listing_detail(request, pk: int):
    listing = get_object_or_404(Listing, pk=pk)
    unavailable_days = [d.date.isoformat() for d in listing.unavailable_dates.all()]
    contact_link = ""
    if listing.owner_email:
        subject = f"{listing.title} ijarasi uchun"
        body = (
            f"Assalomu alaykum, {listing.owner_name}! "
            f"{listing.title} uskunasini ijaraga olish haqida bog'lanmoqchiman."
        )
        contact_link = f"mailto:{listing.owner_email}?subject={subject}&body={body}"
    return render(
        request,
        "listings/detail.html",
        {
            "listing": listing,
            "unavailable_days": unavailable_days,
            "contact_link": contact_link,
        },
    )


@user_passes_test(lambda u: u.is_superuser, login_url="/admin/login/")
def create_listing(request):
    if request.method == "POST":
        form = ListingForm(request.POST, request.FILES)
        if form.is_valid():
            listing = form.save()
            for date in form.cleaned_data.get("unavailable_dates_text", []):
                UnavailableDate.objects.get_or_create(listing=listing, date=date)
            return redirect(reverse("listing_detail", args=[listing.pk]))
    else:
        form = ListingForm()

    return render(request, "listings/create.html", {"form": form})
