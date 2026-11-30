from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator
from django.core.exceptions import ValidationError

def validate_profile_image(file):
 if file.size>2*1024*1024: raise ValidationError('Profile image must be 2 MB or smaller.')

class Profile(models.Model):
 user=models.OneToOneField(User,on_delete=models.CASCADE,related_name='profile')
 photo=models.ImageField(upload_to='profile_photos/',blank=True,null=True,validators=[FileExtensionValidator(['jpg','jpeg','png','webp']),validate_profile_image])
 created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self): return f'{self.user.username} profile'
