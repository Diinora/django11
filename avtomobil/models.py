from django.db import models

class Cars(models.Model):
    model_ati=models.CharField(max_length=100)
    year=models.IntegerField()
    color=models.CharField(max_length=100)
    price=models.DecimalField(max_digits=12,decimal_places=2)
    brend=models.CharField(max_length=100)

class Driver(models.Model):
    dr_ati=models.CharField(max_length=100)
    dr_surname=models.CharField(max_length=100,blank=True)
    dr_jasi=models.IntegerField()
    lisenziya_number=models.CharField(max_length=100)
    phone=models.CharField(max_length=25)

class Garage(models.Model):
    name=models.CharField(max_length=100)
    location=models.CharField(max_length=200)
    iyesi=models.CharField(max_length=100)
    ashiliw_waqti=models.TimeField()
    jabiliw_waqti=models.TimeField()

class Duzetiw(models.Model):
    mashina_modeli=models.CharField(max_length=100)
    problem=models.CharField(max_length=100)
    duzetiw_sanesi=models.DateField()
    usta_ati=models.CharField(max_length=100)
    jagdayi=models.CharField(max_length=100)

class Sugurta(models.Model):
    car_model=models.CharField(max_length=100)
    mashina_iyesi=models.CharField(max_length=100)
    kompaniya_ati=models.CharField(max_length=100)
    baslaniwi=models.DateField()
    tawsiliwi=models.DateField()
    

