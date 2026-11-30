from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError
from django.utils import timezone
class Workshop(models.Model):
 title=models.CharField(max_length=180)
 speaker_name=models.CharField(max_length=120)
 speaker_email=models.EmailField()
 session_date=models.DateField()
 start_time=models.TimeField()
 end_time=models.TimeField()
 venue=models.CharField(max_length=180)
 seat_limit=models.PositiveIntegerField(validators=[MinValueValidator(1)])
 description=models.TextField()
 category=models.CharField(max_length=80,default='Technical Workshop')
 created_by=models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True,related_name='created_workshops')
 created_at=models.DateTimeField(auto_now_add=True)
 updated_at=models.DateTimeField(auto_now=True)
 class Meta: ordering=['session_date','start_time']
 def clean(self):
  if self.session_date and self.session_date<timezone.localdate(): raise ValidationError({'session_date':'Session date cannot be in the past.'})
  if self.start_time and self.end_time and self.end_time<=self.start_time: raise ValidationError({'end_time':'End time must be after start time.'})
 def __str__(self):return self.title
class WorkshopProposal(models.Model):
 STATUS=[('pending','Pending Review'),('approved','Approved'),('rejected','Declined')]
 submitter=models.ForeignKey(User,on_delete=models.CASCADE,related_name='workshop_proposals')
 title=models.CharField(max_length=180);speaker_name=models.CharField(max_length=120);speaker_email=models.EmailField();session_date=models.DateField();start_time=models.TimeField();end_time=models.TimeField();venue=models.CharField(max_length=180);seat_limit=models.PositiveIntegerField(validators=[MinValueValidator(1)]);category=models.CharField(max_length=80);description=models.TextField();status=models.CharField(max_length=12,choices=STATUS,default='pending');created_at=models.DateTimeField(auto_now_add=True)
 def clean(self):
  if self.session_date and self.session_date<timezone.localdate():raise ValidationError({'session_date':'Proposed date must be in the future.'})
  if self.start_time and self.end_time and self.end_time<=self.start_time:raise ValidationError({'end_time':'End time must be after start time.'})
 def __str__(self):return self.title
