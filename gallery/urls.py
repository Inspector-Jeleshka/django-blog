from django.urls import path

from gallery import views

urlpatterns = [
    path("", views.index, name="gallery"),
    path("image/<int:image_id>", views.image, name="gallery_image"),
]
