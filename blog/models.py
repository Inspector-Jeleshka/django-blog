from django.db import models
from django.urls import reverse


class PublishedManager(models.Manager):
    """Менеджер, возвращающий только опубликованные записи."""

    def get_queryset(self):
        return super().get_queryset().filter(is_published=Post.Status.PUBLISHED)


class Post(models.Model):
    """Публикация универсального личного блога."""

    class Status(models.IntegerChoices):
        DRAFT = 0, "Черновик"
        PUBLISHED = 1, "Опубликовано"

    title = models.CharField(max_length=255, verbose_name="Заголовок")
    slug = models.SlugField(
        max_length=255,
        unique=True,
        db_index=True,
        verbose_name="URL",
    )
    content = models.TextField(blank=True, verbose_name="Содержимое")
    category = models.CharField(max_length=100, verbose_name="Категория")
    category_slug = models.SlugField(max_length=100, verbose_name="URL категории")
    time_create = models.DateTimeField(auto_now_add=True, verbose_name="Время создания")
    time_update = models.DateTimeField(auto_now=True, verbose_name="Время изменения")
    is_published = models.BooleanField(
        choices=Status.choices,
        default=Status.DRAFT,
        verbose_name="Статус",
    )

    objects = models.Manager()
    published = PublishedManager()

    class Meta:
        verbose_name = "Публикация"
        verbose_name_plural = "Публикации"
        ordering = ["-time_create"]
        indexes = [models.Index(fields=["-time_create"], name="blog_post_time_idx")]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("post", kwargs={"post_slug": self.slug})
