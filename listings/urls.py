from django.urls import path

from . import views

urlpatterns = [
    path("", views.listing_list, name="listing_list"),
    path("how-it-works/", views.how_it_works, name="how_it_works"),
    path("add/", views.create_listing, name="create_listing"),
    path("<int:pk>/", views.listing_detail, name="listing_detail"),
]
