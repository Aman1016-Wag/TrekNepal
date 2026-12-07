
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404

from rest_framework import generics
from rest_framework.permissions import (
    AllowAny,
    IsAdminUser,
    IsAuthenticated,
)

from Treks.permissions import IsOwnerOrReadOnly

from .models import Category, Post, Comment
from .serializers import (
    CategorySerializer,
    PostSerializer,
    CommentSerializer,
)


class CategoryListAPIView(generics.ListAPIView):

    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]


class PostListCreateAPIView(generics.ListCreateAPIView):

    serializer_class = PostSerializer

    filterset_fields = ["category__slug"]

    search_fields = [
        "title",
        "excerpt",
        "body",
        "tags",
    ]

    def get_queryset(self):

        return Post.objects.filter(
            status="published"
        ).select_related(
            "category",
            "author",
            "related_trek",
        ).annotate(
            comment_count=Count(
                "comments",
                filter=Q(comments__is_approved=True),
                distinct=True,
            )
        )

    def get_permissions(self):

        if self.request.method == "POST":
            return [IsAdminUser()]

        return [AllowAny()]

    def perform_create(self, serializer):

        serializer.save(author=self.request.user)


class PostDetailAPIView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = PostSerializer
    lookup_field = "slug"

    def get_queryset(self):

        queryset = Post.objects.select_related(
            "category",
            "author",
            "related_trek",
        ).annotate(
            comment_count=Count(
                "comments",
                filter=Q(comments__is_approved=True),
                distinct=True,
            )
        )

        if not self.request.user.is_staff:
            queryset = queryset.filter(status="published")

        return queryset

    def get_permissions(self):

        if self.request.method in ["PUT", "PATCH", "DELETE"]:
            return [IsAdminUser()]

        return [AllowAny()]


class CommentListCreateAPIView(generics.ListCreateAPIView):

    serializer_class = CommentSerializer

    def get_queryset(self):

        return Comment.objects.filter(
            post__slug=self.kwargs["slug"],
            post__status="published",
            is_approved=True,
        ).select_related(
            "user",
            "post",
        )

    def get_permissions(self):

        if self.request.method == "POST":
            return [IsAuthenticated()]

        return [AllowAny()]

    def perform_create(self, serializer):

        post = get_object_or_404(
            Post,
            slug=self.kwargs["slug"],
            status="published",
        )

        serializer.save(
            user=self.request.user,
            post=post,
        )


class CommentDetailAPIView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = CommentSerializer
    lookup_url_kwarg = "comment_id"

    def get_queryset(self):

        return Comment.objects.filter(
            post__slug=self.kwargs["slug"]
        ).select_related(
            "user",
            "post",
        )

    def get_permissions(self):

        return [
            IsOwnerOrReadOnly(),
        ]
