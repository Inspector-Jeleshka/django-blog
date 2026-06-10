from django.http import HttpResponse


def index(request):
    return HttpResponse("<h1>Страница с изображениями галереи.</h1>")


def image(request, image_id):
    return HttpResponse(f"Изображение номер {image_id}")
