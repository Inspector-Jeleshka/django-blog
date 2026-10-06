from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .models import Post


menu = [
    {"title": "Главная", "url_name": "home"},
    {"title": "Категории", "url_name": "categories"},
    {"title": "О сайте", "url_name": "about"},
]


def get_common_context(title, cat_selected=None):
    return {
        "title": title,
        "menu": menu,
        "cat_selected": cat_selected,
    }


def get_categories_from_db():
    """Возвращает список категорий, встречающихся в опубликованных постах."""
    rows = (
        Post.published.order_by("category", "category_slug")
        .values("category", "category_slug")
        .distinct()
    )
    return [{"title": row["category"], "slug": row["category_slug"]} for row in rows]


def index(request):
    data = get_common_context("Главная страница блога")
    data["posts"] = Post.published.all()
    return render(request, "blog/index.html", context=data)


def categories(request):
    data = get_common_context("Категории блога")
    data["categories"] = get_categories_from_db()
    return render(request, "blog/categories.html", context=data)


def category(request, category_slug):
    posts = Post.published.filter(category_slug=category_slug)
    first_post = posts.first()
    if first_post is None:
        raise Http404("Категория не найдена")

    data = get_common_context(
        f"Категория: {first_post.category}",
        cat_selected=category_slug,
    )
    data["posts"] = posts
    return render(request, "blog/index.html", context=data)


def show_post(request, post_slug):
    post = get_object_or_404(Post.published, slug=post_slug)
    data = get_common_context(post.title, cat_selected=post.category_slug)
    data["post"] = post
    return render(request, "blog/post_detail.html", context=data)


def archive(request, year):
    if year > 2026:
        return redirect("home", permanent=True)
    return HttpResponse(f"Архивные записи за {year} год")


def about(request):
    data = get_common_context("О сайте")
    return render(request, "blog/about.html", context=data)
