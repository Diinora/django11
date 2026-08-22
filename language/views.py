from django.http import HttpResponse


def index(request):
    return HttpResponse(f"welcome!")

def kurs(request):
    return HttpResponse(f"Bizde ingliz, rus, arab tili kurslari bar")

def mag(request):   
    return HttpResponse(f"Kurs:")

def baha(request):
    return HttpResponse(f"ayliq summa:")

def registraciya(request):
    return HttpResponse(f"!")