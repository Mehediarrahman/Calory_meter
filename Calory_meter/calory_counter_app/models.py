from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUserModel(AbstractUser):
    def __str__(self):
        return self.username

class UserInfoModel(models.Model):
    GENDER = [
        ('Male','Male'),
        ('Female','Female'),
    ]
    user = models.OneToOneField(CustomUserModel, on_delete=models.CASCADE, related_name='user_info') 
    name = models.CharField(max_length=50, null=True)
    age = models.FloatField(null=True)
    gender = models.CharField(choices=GENDER, max_length=150, null=True)
    hieght = models.FloatField(null=True)   
    weight = models.FloatField(null=True)   
    bmr = models.FloatField(null=True)   
    
    def __str__(self):
        return f"{self.name}"
    
class ConsumedCaloryModel(models.Model):
    user = models.ForeignKey(CustomUserModel, on_delete=models.CASCADE,related_name='calory_info' )
    item = models.CharField(max_length=50, null=True) 
    calory_consumed = models.FloatField(null=True)
    date = models.DateField(auto_now_add=True,null=True)
    
    def __str__(self):
        return f"{self.item}"