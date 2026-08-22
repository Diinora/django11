from django.http import HttpResponse

def index(request):
    return HttpResponse(f"Kino teatrimizga xush kelibsiz!")

def film(request):
    return HttpResponse(f"Hazirde ... film korsetilmekte")

def mag(request):    
    return HttpResponse(f"magliwmat:")

def baha(request):
    return HttpResponse(f"bilet bahasi:")

def seans(request):
    return HttpResponse(f"Seanslar: ")
