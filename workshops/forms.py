from django import forms
from django.utils import timezone
from .models import Workshop,WorkshopProposal
class WorkshopForm(forms.ModelForm):
 class Meta:
  model=Workshop;fields=['title','speaker_name','speaker_email','session_date','start_time','end_time','venue','seat_limit','category','description']
  widgets={'session_date':forms.DateInput(attrs={'type':'date'}),'start_time':forms.TimeInput(attrs={'type':'time'}),'end_time':forms.TimeInput(attrs={'type':'time'}),'description':forms.Textarea(attrs={'rows':5})}
 def clean_session_date(self):
  d=self.cleaned_data['session_date']
  if d<timezone.localdate():raise forms.ValidationError('Choose today or a future date.')
  return d
 def clean(self):
  cleaned=super().clean()
  if cleaned.get('start_time') and cleaned.get('end_time') and cleaned['end_time']<=cleaned['start_time']:self.add_error('end_time','End time must be later than start time.')
  return cleaned
class ProposalForm(forms.ModelForm):
 class Meta:
  model=WorkshopProposal;fields=['title','speaker_name','speaker_email','session_date','start_time','end_time','venue','seat_limit','category','description']
  widgets={'session_date':forms.DateInput(attrs={'type':'date'}),'start_time':forms.TimeInput(attrs={'type':'time'}),'end_time':forms.TimeInput(attrs={'type':'time'}),'description':forms.Textarea(attrs={'rows':5})}
 def clean_session_date(self):
  d=self.cleaned_data['session_date']
  if d<timezone.localdate():raise forms.ValidationError('Choose a future date.')
  return d
 def clean(self):
  c=super().clean()
  if c.get('start_time') and c.get('end_time') and c['end_time']<=c['start_time']:self.add_error('end_time','End time must be later than start time.')
  return c
