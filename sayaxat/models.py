from django.db import models

class Manzil(models.Model):
    country_ati=models.CharField(max_length=100)
    magliwmat=models.TextField()
    jaqsi_mawsim=models.TextField()
    ortasha_summa=models.DecimalField(max_digits=12, decimal_places=2)
    reytng=models.DecimalField(max_digits=3, decimal_places=1)

class Tur(models.Model):
    tur_ati=models.CharField(max_length=100)
    manzil_ati=models.ForeignKey(Manzil,on_delete=models.CASCADE)
    dawam_kun=models.IntegerField()
    narxii=models.DecimalField(max_digits=12, decimal_places=2)
    baslaniw_sanesi= models.DateField()

class Sayahatshi(models.Model):
    s_ati = models.CharField(max_length=100)
    s_surname = models.CharField(max_length=100)
    s_jasi = models.IntegerField()
    pasport_number = models.CharField(max_length=50)
    mamleket = models.CharField(max_length=100)

class Miymanxana(models.Model):
    m_ati = models.CharField(max_length=100)
    m_manzili = models.CharField(max_length=200)
    juldiz_sani = models.IntegerField()
    birkun_sum = models.DecimalField(max_digits=10, decimal_places=2)
    xana_sani = models.IntegerField()
   

class Bron(models.Model):
    sayahatshi_ati = models.ForeignKey(Sayahatshi,on_delete=models.CASCADE)
    tur_ati = models.ForeignKey(Tur,on_delete=models.CASCADE)
    miymanxana_ati = models.ForeignKey(Miymanxana,on_delete=models.CASCADE)
    bron_sanesi = models.DateField()
    uliwma_sum = models.DecimalField(max_digits=12, decimal_places=2)
   
