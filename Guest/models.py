from django.db import models
from Admin.models import tbl_place
# Create your models here.

class tbl_user(models.Model):
    place = models.ForeignKey(tbl_place, on_delete=models.CASCADE)
    user_name = models.CharField(max_length=100)
    user_email = models.EmailField()
    user_password = models.CharField(max_length=100)
    user_photo = models.FileField(upload_to='user_photos/')