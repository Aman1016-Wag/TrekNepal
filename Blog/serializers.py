
from rest_framework import serializers

from .models import Category, Post, Comment


class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category

        fields = [
            "id",
            "name",
            "slug",
        ]

        read_only_fields = [
            "id",
            "slug",
        ]


class PostSerializer(serializers.ModelSerializer):

    category_name = serializers.CharField(
        source="category.name",
        read_only=True
    )

    author_username = serializers.CharField(
        source="author.username",
        read_only=True
    )

    comment_count = serializers.IntegerField(
        read_only=True
    )

    class Meta:
        model = Post

        fields = [
            "id",
            "title",
            "slug",
            "excerpt",
            "body",
            "cover_image",
            "status",
            "published_at",
            "tags",
            "category",
            "category_name",
            "author",
            "author_username",
            "related_trek",
            "comment_count",
        ]

        read_only_fields = [
            "id",
            "slug",
            "author",
            "author_username",
            "category_name",
            "comment_count",
        ]


class CommentSerializer(serializers.ModelSerializer):

    username = serializers.CharField(
        source="user.username",
        read_only=True
    )

    class Meta:
        model = Comment

        fields = [
            "id",
            "post",
            "user",
            "username",
            "body",
            "created_at",
            "is_approved",
        ]

        read_only_fields = [
            "id",
            "post",
            "user",
            "username",
            "created_at",
            "is_approved",
        ]
