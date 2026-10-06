from django import template

from blog.models import Post

register = template.Library()


@register.simple_tag()
def posts_count(posts):
    """Возвращает количество записей, переданных в шаблон."""
    return len(posts) if posts is not None else 0


@register.inclusion_tag("blog/includes/categories_list.html")
def show_categories(cat_selected=None):
    """Выводит категории опубликованных записей из базы данных."""
    rows = (
        Post.published.order_by("category", "category_slug")
        .values("category", "category_slug")
        .distinct()
    )
    categories = [
        {"title": row["category"], "slug": row["category_slug"]}
        for row in rows
    ]
    return {
        "categories": categories,
        "cat_selected": cat_selected,
    }
