from django.db import models

class home(models.Model):
    user= models.CharField(max_length=100)
    email= models.EmailField()
    mobile= models.CharField(max_length=50)
    comment= models.CharField(max_length=200)

    