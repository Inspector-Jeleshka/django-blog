from django.contrib import admin
from django.urls import include, path

from siteblog.views import page_not_found

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("blog.urls")),
    path("gallery/", include("gallery.urls")),
]

handler404 = page_not_found
