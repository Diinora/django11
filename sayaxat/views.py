from django.http import HttpResponse
def index(request):
    return HttpResponse("welcome")

def tur(request):
    return HttpResponse("bizde ... artiq turlar bar")

def mag(request):
    return HttpResponse("magliwmat:")
def bron(request):
    return HttpResponse("bron qilindi")
def baylanis(request):
    return HttpResponse("baylanis ushin:")
