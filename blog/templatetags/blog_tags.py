from django import template

from blog.views import categories_db

register = template.Library()


@register.simple_tag()
def posts_count(posts):
    """Возвращает количество записей, переданных в шаблон."""
    return len(posts) if posts is not None else 0


@register.inclusion_tag("blog/includes/categories_list.html")
def show_categories(cat_selected=None):
    """Выводит список категорий блога и подсвечивает выбранную категорию."""
    return {
        "categories": categories_db,
        "cat_selected": cat_selected,
    }
