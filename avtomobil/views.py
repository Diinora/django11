from django.http import HttpResponse
def index(request):
    return HttpResponse('welcome')

def avtomobil(request):
    return HttpResponse('.... artiq avtomobil turi bar')

def mag(request):
    return HttpResponse("magliwat:")
def baha(request):
    return HttpResponse("bahalari:")

def baylanis(request):
    return HttpResponse('baylanis ushin:')
    