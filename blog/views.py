from django.http import HttpResponse
from django.shortcuts import redirect, render


def index(request):
    return render(request, 'blog/index.html')


def categories(request):
    if request.GET:
        print(request.GET)

    return render(request, 'blog/categories.html')


def category(request, category_name):
    return HttpResponse(f'Категория {category_name}')


def archive(request, year):
    if year > 2026:
        redirect(index, permanent=True)
    return HttpResponse(f'Архивный пост {year} года')


def about(request):
    return render(request, 'blog/about.html')