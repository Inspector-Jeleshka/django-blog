from django.urls import path, register_converter

from blog import views
from blog.FourDigitYear import FourDigitYearConverter

register_converter(FourDigitYearConverter, "year4")

urlpatterns = [
    path("", views.index, name="home"),
    path("categories/", views.categories, name="categories"),
    path("categories/<slug:category_slug>/", views.category, name="category"),
    path("post/<slug:post_slug>/", views.show_post, name="post"),
    path("archive/<year4:year>/", views.archive, name="archive"),
    path("about/", views.about, name="about"),
]
