from django.db import models

class Til(models.Model):
    nomi=models.CharField(max_length=100)
    kodi=models.CharField(max_length=100)
    country=models.CharField(max_length=100)
    qiyinliq_darejesi=models.CharField(max_length=100)
    soyleshiler_sani=models.BigIntegerField()

class Student(models.Model):
    st_name=models.CharField(max_length=100)
    st_surname=models.CharField(max_length=100)
    st_jasi=models.IntegerField()
    st_darejesi=models.CharField(max_length=100)
    uyrenip_Atirgan_til=models.CharField(max_length=100)

class Ustaz(models.Model):
    ustaz_ati=models.CharField(max_length=100)
    ustaz_surname=models.CharField(max_length=100)
    mutaxassislik=models.CharField(max_length=100)
    smena=models.IntegerField()
    telefon=models.CharField(max_length=100)

class Kurs(models.Model):
    kurs_ati=models.CharField(max_length=100)
    til_nomi=models.CharField(max_length=100)
    dawamiyligi_ay=models.IntegerField()
    summa=models.DecimalField(max_digits=10,decimal_places=2)
    ustaz_name=models.CharField(max_length=100)

class Dars(models.Model):
    kurs_ati=models.ForeignKey(Kurs,on_delete=models.CASCADE)
    tema=models.CharField(max_length=100)
    dars_sane=models.DateField()
    minut_dawam=models.IntegerField()
    jagdayi=models.CharField(max_length=100)
