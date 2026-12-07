from django.db.models import Count, Q
from django.shortcuts import render, get_object_or_404

from Treks.models import Trek
from Blog.models import Post, Category


def home(request):
    featured_treks = Trek.objects.all()[:6]

    return render(
        request,
        "pages/home.html",
        {"featured_treks": featured_treks}
    )


def about(request):
    return render(request, "pages/about.html")


def contact(request):
    return render(request, "pages/contact.html")


def treks(request):
    return render(request, "pages/treks.html")


def trek_detail(request, slug):
    return render(
        request,
        "pages/trek_detail.html",
        {"trek_slug": slug}
    )


# Travel Guide - Blog listing
def blog_list(request):
    posts = Post.objects.filter(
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

    search_query = request.GET.get("q", "").strip()
    category_slug = request.GET.get("category", "").strip()

    if search_query:
        posts = posts.filter(
            Q(title__icontains=search_query)
            | Q(excerpt__icontains=search_query)
            | Q(body__icontains=search_query)
            | Q(tags__icontains=search_query)
        )

    if category_slug:
        posts = posts.filter(category__slug=category_slug)

    categories = Category.objects.all()

    return render(
        request,
        "blog/post_list.html",
        {
            "posts": posts,
            "categories": categories,
            "search_query": search_query,
            "selected_category": category_slug,
        }
    )


# Travel Guide - Individual article
def blog_detail(request, slug):
    post = get_object_or_404(
        Post.objects.filter(
            status="published"
        ).select_related(
            "category",
            "author",
            "related_trek",
        ),
        slug=slug,
    )

    comments = post.comments.filter(
        is_approved=True
    ).select_related("user")

    return render(
        request,
        "blog/post_detail.html",
        {
            "post": post,
            "comments": comments,
        }
    )
