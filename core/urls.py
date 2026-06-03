from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from core.yasg import urlpatterns_yasg

urlpatterns = [
    path("api/landing/admin/", admin.site.urls),
    path("api/landing/v1/", include("apps.settings.urls")),
    path("api/landing/", include(urlpatterns_yasg)),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
