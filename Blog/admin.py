
from django.contrib import admin

from .models import Category, Post, Comment


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "slug",
    )

    search_fields = (
        "name",
    )

    prepopulated_fields = {
        "slug": ("name",)
    }


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "category",
        "author",
        "status",
        "published_at",
    )

    list_filter = (
        "status",
        "category",
        "published_at",
    )

    search_fields = (
        "title",
        "excerpt",
        "body",
        "tags",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }

    readonly_fields = ()

    date_hierarchy = "published_at"


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):

    list_display = (
        "post",
        "user",
        "is_approved",
        "created_at",
    )

    list_filter = (
        "is_approved",
        "created_at",
    )

    search_fields = (
        "post__title",
        "user__username",
        "body",
    )

    readonly_fields = ("created_at",)
