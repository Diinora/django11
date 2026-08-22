from django.db import models
class Film(models.Model):
    film_ati=models.CharField(max_length=100)
    film_janr=models.CharField(max_length=100)
    film_dawamiyligi=models.IntegerField()
    shiqqqan_sane=models.DateField()
    reytingi=models.DecimalField(max_digits=3,decimal_places=1)

class Aktyor(models.Model):
    actyor_name=models.CharField(max_length=100)
    actyor_surname=models.CharField(max_length=100)
    biografiyasi=models.TextField()
    millati=models.CharField(max_length=100)
    gender=models.CharField(max_length=50)

class Rejissor(models.Model):
    rejisyor_name=models.CharField(max_length=100)
    rejisyor_surname=models.CharField(max_length=100)
    r_jasi=models.IntegerField()
    mukofat_soni=models.IntegerField()
    tajriybe_jili=models.IntegerField()

class Kinoteatr(models.Model):
    k_name=models.CharField(max_length=100)
    manzili=models.CharField(max_length=100)
    zal_sani=models.IntegerField()
    orindiqlar=models.IntegerField()
    ashiliw_waqti=models.TimeField()

class Bilet(models.Model):
    film_ati=models.CharField(max_length=100)
    teatr_ati=models.CharField(max_length=100)
    orindiq_number=models.IntegerField()
    narxi=models.DecimalField(max_digits=10,decimal_places=2)
    seans_sane=models.DateField()

    
