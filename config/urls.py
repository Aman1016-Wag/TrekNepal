from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from Blog.views import CategoryListAPIView


urlpatterns = [
    # Django administration
    path("admin/", admin.site.urls),

    # Django REST Framework authentication
    path("api-auth/", include("rest_framework.urls")),

    # JWT authentication
    path(
        "api/v1/auth/token/",
        TokenObtainPairView.as_view(),
        name="token_obtain_pair",
    ),
    path(
        "api/v1/auth/token/refresh/",
        TokenRefreshView.as_view(),
        name="token_refresh",
    ),

    # API v1 - Treks
    path(
        "api/v1/treks/",
        include("Treks.urls"),
    ),

    # API v1 - Blog posts
    path(
        "api/v1/posts/",
        include("Blog.urls"),
    ),

    # API v1 - Categories
    path(
        "api/v1/categories/",
        CategoryListAPIView.as_view(),
        name="category_list",
    ),

    # Frontend website pages
    path("", include("Pages.urls")),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )