from django.db import models

# Create your models here.
class Catogery(models.Model):
    catid=models.IntegerField(primary_key=True)
    catname=models.CharField(max_length=20)
    def __str__(self):
        return self.catname
class products(models.Model):
    prdno=models.IntegerField(primary_key=True)
    prdname=models.CharField(max_length=20)
    quantity=models.IntegerField()
    price=models.IntegerField()
    Catogery=models.ForeignKey(Catogery,on_delete=models.SET_NULL,null=True)
    image=models.ImageField(upload_to='product_image/',blank=True)
    
    def __str__(self):
        return self.prdname
    
    
