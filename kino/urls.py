from django.urls import path
from .views import index,film,mag,baha,seans
urlpatterns=[
    path('index',index),
    path('film',film),
    path('mag',mag),
    path('baha',baha),
    path('seans',seans)
]