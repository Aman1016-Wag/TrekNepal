
from django.urls import path

from .views import (
    TrekListCreateAPIView,
    TrekDetailAPIView,
    ReviewListCreateAPIView,
    ReviewDetailAPIView,
)


app_name = "treks"

urlpatterns = [
    # Trek APIs
    path(
        "",
        TrekListCreateAPIView.as_view(),
        name="trek_list",
    ),

    path(
        "<slug:slug>/",
        TrekDetailAPIView.as_view(),
        name="trek_detail",
    ),

    # Review APIs
    path(
        "<slug:slug>/reviews/",
        ReviewListCreateAPIView.as_view(),
        name="review_list_create",
    ),

    path(
        "<slug:slug>/reviews/<int:review_id>/",
        ReviewDetailAPIView.as_view(),
        name="review_detail",
    ),
]
