from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/", include("apps.platform.accounts.api.urls")),
    path("api/v1/finance/", include("apps.finance.hub.urls")),
]
