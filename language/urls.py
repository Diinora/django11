from django.urls import path
from .views import index,kurs,mag,baha,registraciya
urlpatterns=[
    path('index',index),
    path('kurs',kurs),
    path('mag',mag),
    path('baha',baha),
    path('registraciya',registraciya)
]