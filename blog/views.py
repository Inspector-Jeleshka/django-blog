from django.http import Http404, HttpResponse
from django.shortcuts import redirect, render


menu = [
    {"title": "Главная", "url_name": "home"},
    {"title": "Категории", "url_name": "categories"},
    {"title": "О сайте", "url_name": "about"},
]

categories_db = [
    {"title": "Программирование", "slug": "programming"},
    {"title": "Учёба", "slug": "study"},
    {"title": "Личные заметки", "slug": "personal"},
    {"title": "Обзоры", "slug": "reviews"},
    {"title": "Фотогалерея", "slug": "gallery"},
    {"title": "Разное", "slug": "other"},
]

posts_db = [
    {
        "id": 1,
        "title": "Как я начал вести универсальный блог",
        "slug": "kak-ya-nachal-vesti-blog",
        "category": "Личные заметки",
        "category_slug": "personal",
        "created_at": "08.06.2026",
        "is_published": True,
        "content": """Этот сайт задуман как универсальный блог без строгой тематической привязки.
Здесь можно публиковать учебные материалы, личные заметки, небольшие обзоры,
фотографии и записи о программировании. Такой формат удобен тем, что не ограничивает
автора одной темой и позволяет постепенно развивать проект.""",
    },
    {
        "id": 2,
        "title": "Заметка по шаблонам Django",
        "slug": "django-templates-note",
        "category": "Программирование",
        "category_slug": "programming",
        "created_at": "09.06.2026",
        "is_published": True,
        "content": """Шаблоны Django позволяют отделить HTML-разметку от логики представлений.
В этой лабораторной работе используются передача данных в шаблон, фильтры,
теги if и for, наследование шаблонов, include, а также пользовательские теги.""",
    },
    {
        "id": 4,
        "title": "Подборка идей для будущих публикаций",
        "slug": "future-posts-ideas",
        "category": "Разное",
        "category_slug": "other",
        "created_at": "11.06.2026",
        "is_published": True,
        "content": """В блог можно добавить подборки книг, заметки о технологиях, рассказы о проектах,
короткие инструкции, обзоры приложений и публикации с изображениями из галереи.""",
    },
    {
        "id": 5,
        "title": "Черновик скрытой публикации",
        "slug": "draft-post",
        "category": "Разное",
        "category_slug": "other",
        "created_at": "12.06.2026",
        "is_published": False,
        "content": "Эта запись является черновиком и не должна отображаться в ленте.",
    },
]


def get_common_context(title, cat_selected=None):
    return {
        "title": title,
        "menu": menu,
        "cat_selected": cat_selected,
    }


def get_published_posts():
    return [post for post in posts_db if post["is_published"]]


def index(request):
    data = get_common_context("Главная страница блога", cat_selected=None)
    data["posts"] = get_published_posts()
    return render(request, "blog/index.html", context=data)


def categories(request):
    data = get_common_context("Категории блога", cat_selected=None)
    data["categories"] = categories_db
    return render(request, "blog/categories.html", context=data)


def category(request, category_slug):
    category_item = next(
        (cat for cat in categories_db if cat["slug"] == category_slug), None
    )
    if category_item is None:
        raise Http404("Категория не найдена")

    data = get_common_context(
        f"Категория: {category_item['title']}", cat_selected=category_slug
    )
    data["posts"] = [
        post for post in get_published_posts() if post["category_slug"] == category_slug
    ]
    return render(request, "blog/index.html", context=data)


def show_post(request, post_slug):
    post = next(
        (
            item
            for item in posts_db
            if item["slug"] == post_slug and item["is_published"]
        ),
        None,
    )
    if post is None:
        raise Http404("Пост не найден")

    data = get_common_context(post["title"], cat_selected=post["category_slug"])
    data["post"] = post
    return render(request, "blog/post_detail.html", context=data)


def archive(request, year):
    if year > 2026:
        redirect("home", permanent=True)
    return HttpResponse(f"Архивный записи за {year} год")


def about(request):
    data = get_common_context("О сайте", cat_selected=None)
    return render(request, "blog/about.html", context=data)
