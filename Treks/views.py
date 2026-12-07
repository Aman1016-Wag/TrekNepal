
from django.db.models import Avg, Count
from django.shortcuts import get_object_or_404

from rest_framework import generics
from rest_framework.permissions import (
    AllowAny,
    IsAdminUser,
    IsAuthenticated,
    IsAuthenticatedOrReadOnly,
)

from .models import Trek, Review
from .serializers import TrekSerializer, ReviewSerializer
from .permissions import IsOwnerOrReadOnly


class TrekListCreateAPIView(generics.ListCreateAPIView):

    serializer_class = TrekSerializer

    filterset_fields = ["region", "difficulty"]

    search_fields = [
        "name",
        "region",
        "description",
    ]

    ordering_fields = [
        "name",
        "average_rating",
        "duration_days",
        "max_altitude_m",
    ]

    ordering = ["name"]

    def get_queryset(self):
        return Trek.objects.annotate(
            average_rating=Avg("reviews__rating"),
            review_count=Count("reviews", distinct=True),
        )

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAdminUser()]

        return [AllowAny()]


class TrekDetailAPIView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = TrekSerializer

    lookup_field = "slug"

    def get_queryset(self):
        return Trek.objects.annotate(
            average_rating=Avg("reviews__rating"),
            review_count=Count("reviews", distinct=True),
        )

    def get_permissions(self):
        if self.request.method in ["PUT", "PATCH", "DELETE"]:
            return [IsAdminUser()]

        return [AllowAny()]


class ReviewListCreateAPIView(generics.ListCreateAPIView):

    serializer_class = ReviewSerializer

    def get_queryset(self):
        return Review.objects.filter(
            trek__slug=self.kwargs["slug"]
        ).select_related("user", "trek")

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAuthenticated()]

        return [AllowAny()]

    def perform_create(self, serializer):
        trek = get_object_or_404(
            Trek,
            slug=self.kwargs["slug"]
        )

        serializer.save(
            user=self.request.user,
            trek=trek
        )


class ReviewDetailAPIView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = ReviewSerializer

    lookup_url_kwarg = "review_id"

    def get_queryset(self):
        return Review.objects.filter(
            trek__slug=self.kwargs["slug"]
        ).select_related("user", "trek")

    def get_permissions(self):
        return [
            IsAuthenticatedOrReadOnly(),
            IsOwnerOrReadOnly(),
        ]
