from django.db import models

# Create your models here.
class User(models.Model):
    name = models.CharField(max_length=100)
    # email = models.EmailField(unique=True)
    age = models.IntegerField()
    # dept = models.CharField(max_length=100)
    
    
    # To create string version of the model
    def __str__(self):
        return self.name
    