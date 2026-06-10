from django.core.management.base import BaseCommand

from blog.models import Post


class Command(BaseCommand):
    help = (
        "Заполняет таблицу blog_post начальными публикациями для лабораторной работы."
    )

    def handle(self, *args, **options):
        posts = [
            {
                "title": "Как я начал вести универсальный блог",
                "category": "Личные заметки",
                "category_slug": "personal",
                "is_published": True,
                "content": """Этот сайт задуман как универсальный блог без строгой тематической привязки.
Здесь можно публиковать учебные материалы, личные заметки, небольшие обзоры,
фотографии и записи о программировании.""",
            },
            {
                "title": "Заметка по шаблонам Django",
                "category": "Программирование",
                "category_slug": "programming",
                "is_published": True,
                "content": """Шаблоны Django позволяют отделить HTML-разметку от логики представлений.
В проекте уже используются наследование шаблонов, include, фильтры и пользовательские теги.""",
            },
            {
                "title": "Небольшой обзор полезных привычек студента",
                "category": "Учёба",
                "category_slug": "study",
                "is_published": True,
                "content": """Для учебных проектов полезно заранее вести список задач, регулярно делать коммиты,
оформлять README и оставлять понятные пояснения к коду.""",
            },
            {
                "title": "Подборка идей для будущих публикаций",
                "category": "Разное",
                "category_slug": "other",
                "is_published": True,
                "content": "В блог можно добавить подборки книг, заметки о технологиях, рассказы о проектах и обзоры приложений.",
            },
            {
                "title": "Черновик скрытой публикации",
                "category": "Разное",
                "category_slug": "other",
                "is_published": False,
                "content": "Эта запись является черновиком и пока не должна отображаться в ленте.",
            },
        ]

        created_count = 0
        for post_data in posts:
            _, created = Post.objects.get_or_create(
                title=post_data["title"],
                defaults=post_data,
            )
            if created:
                created_count += 1

        self.stdout.write(self.style.SUCCESS(f"Добавлено записей: {created_count}"))
