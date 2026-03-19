from django.urls import path, register_converter
from blog import views
from blog.FourDigitYear import FourDigitYearConverter

register_converter(FourDigitYearConverter, 'year4')

urlpatterns = [
    path('', views.index),
    path('categories/', views.categories),
    path('categories/<slug:category_name>', views.category),
    path('/archive/<year4:year>', views.archive),
]