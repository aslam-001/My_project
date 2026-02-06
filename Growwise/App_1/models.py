from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator

# Create your models here.
class Student(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    isto_active = models.BooleanField(default=False)
    

    def __str__(self):
        return f"{self.user.username} "
    
class Course_Details(models.Model):
    Tittle = models.CharField(max_length=29)
    category = models.CharField(max_length=23)
    Price = models.IntegerField()
    Thumbnail  = models.ImageField(upload_to='images/', null=True)
    Description = models.TextField(blank=True, null=True)
    video_reference = models.URLField(max_length=255, blank=True, null=True) 

    def __str__(self):
        return self.Tittle
    
from django.db import models
from django.contrib.auth.models import User

class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_picture = models.ImageField(upload_to='teachers/', null=True, blank=True)
    phone_number = models.CharField()
    is_blocked = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} {self.phone_number}"


        



