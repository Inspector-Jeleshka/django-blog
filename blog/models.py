from django.db import models


class Post(models.Model):
    """Публикация универсального блога."""

    title = models.CharField(max_length=255, verbose_name="Заголовок")
    content = models.TextField(blank=True, verbose_name="Содержимое")
    category = models.CharField(max_length=100, verbose_name="Категория")
    category_slug = models.CharField(max_length=100, verbose_name="URL категории")
    time_create = models.DateTimeField(auto_now_add=True, verbose_name="Время создания")
    time_update = models.DateTimeField(auto_now=True, verbose_name="Время изменения")
    is_published = models.BooleanField(default=True, verbose_name="Опубликовано")

    class Meta:
        verbose_name = "Публикация"
        verbose_name_plural = "Публикации"
        ordering = ["-time_create"]

    def __str__(self):
        return self.title
