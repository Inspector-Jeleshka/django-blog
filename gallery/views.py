from django.http import HttpResponse

def index(request):
    return HttpResponse('<h1>Страница с изображениями галереи.</h1>')

def image(request, id):
    return HttpResponse(f'Изображение номер {id}')