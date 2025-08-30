from django.db import models 
from django.contrib.auth.models import User
# Create your models here.
class Todo(models.Model):
    
    todo=models.CharField(max_length=200)
    image = models.ImageField(upload_to="images/", null=True , blank= True)
    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True ,blank=True)
    

    liked_by=models.ManyToManyField(User, related_name="liked_post" ,blank=True)

    def __str__(self) :
        return self.todo