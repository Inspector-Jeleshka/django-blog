from django.urls import path
from gallery import views

urlpatterns = [
    path('', views.index),
    path('image/<int:id>', views.image),
]