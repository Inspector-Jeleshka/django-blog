from django.http import HttpResponse
from django.shortcuts import redirect

def index(request):
    return HttpResponse('<h1>Главная страница приложения blog.</h1>')

def categories(request):
    if request.GET:
        print(request.GET)

    return HttpResponse('Страница со списком категорий постов.')

def category(request, category_name):
    return HttpResponse(f'Категория {category_name}')

def archive(request, year):
    if year > 2026:
        redirect(index, permanent=True)
    return HttpResponse(f'Архивный пост {year} года')