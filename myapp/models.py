from django.db import models

# Create your models here.
class bookDB(models.Model):
    title=models.CharField(max_length=50,blank=True,null=True)
    author=models.CharField(max_length=50,blank=True,null=True)
    date=models.DateField(blank=True,null=True)
    des=models.CharField(max_length=50,blank=True,null=True)

class userDB(models.Model):
    uname=models.CharField(max_length=50,null=True,blank=True)
    u_password=models.CharField(max_length=50,null=True,blank=True)

    email_address=models.CharField(max_length=50,null=True,blank=True)