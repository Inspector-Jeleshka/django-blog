from django.test import TestCase
from django.urls import reverse

from .models import Post


class BlogDatabaseTests(TestCase):
    def setUp(self):
        self.published_post = Post.objects.create(
            title="Опубликованная запись",
            slug="published-post",
            content="Текст опубликованной записи",
            category="Программирование",
            category_slug="programming",
            is_published=Post.Status.PUBLISHED,
        )
        self.draft_post = Post.objects.create(
            title="Черновик",
            slug="draft-post",
            content="Текст черновика",
            category="Разное",
            category_slug="other",
            is_published=Post.Status.DRAFT,
        )

    def test_published_manager_hides_drafts(self):
        self.assertEqual(list(Post.published.all()), [self.published_post])

    def test_home_page_uses_database(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, self.published_post.title)
        self.assertNotContains(response, self.draft_post.title)

    def test_post_is_opened_by_slug(self):
        response = self.client.get(
            reverse("post", kwargs={"post_slug": self.published_post.slug})
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.published_post.title)

    def test_draft_post_is_not_available_by_slug(self):
        response = self.client.get(
            reverse("post", kwargs={"post_slug": self.draft_post.slug})
        )
        self.assertEqual(response.status_code, 404)
