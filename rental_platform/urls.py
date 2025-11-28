from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from listings.admin import admin_site
from django.contrib.auth import views as auth_views

urlpatterns = [
    path("admin/", admin_site.urls),
    path("login/", auth_views.LoginView.as_view(template_name="login.html", redirect_authenticated_user=True), name="login"),
    path("logout/", auth_views.LogoutView.as_view(next_page="/"), name="logout"),
    path("", include("listings.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
