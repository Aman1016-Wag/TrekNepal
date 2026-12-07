
from django.urls import path

from .views import (
    PostListCreateAPIView,
    PostDetailAPIView,
    CommentListCreateAPIView,
    CommentDetailAPIView,
)


app_name = "blog"

urlpatterns = [
    # Blog posts
    path(
        "",
        PostListCreateAPIView.as_view(),
        name="post_list_create",
    ),

    path(
        "<slug:slug>/",
        PostDetailAPIView.as_view(),
        name="post_detail",
    ),

    # Comments
    path(
        "<slug:slug>/comments/",
        CommentListCreateAPIView.as_view(),
        name="comment_list_create",
    ),

    path(
        "<slug:slug>/comments/<int:comment_id>/",
        CommentDetailAPIView.as_view(),
        name="comment_detail",
    ),
]
