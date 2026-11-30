from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from workshops.models import Workshop
class Registration(models.Model):
 user=models.ForeignKey(User,on_delete=models.CASCADE,related_name='workshop_registrations');workshop=models.ForeignKey(Workshop,on_delete=models.CASCADE,related_name='registrations');created_at=models.DateTimeField(auto_now_add=True)
 class Meta:unique_together=('user','workshop');ordering=['-created_at']
 def clean(self):
  if Registration.objects.filter(workshop=self.workshop).exclude(pk=self.pk).count()>=self.workshop.seat_limit:raise ValidationError('This workshop is full.')
 def __str__(self):return f'{self.user} — {self.workshop}'
