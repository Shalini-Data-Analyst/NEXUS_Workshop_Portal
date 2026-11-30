from django.shortcuts import get_object_or_404,redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Count
from django.utils import timezone
from workshops.models import Workshop
from .models import Registration
@login_required
@transaction.atomic
def register(request,pk):
 if request.method!='POST':return redirect('workshops:detail',pk=pk)
 workshop=get_object_or_404(Workshop.objects.select_for_update(),pk=pk)
 if workshop.session_date<timezone.localdate():messages.error(request,'Registration for past sessions is closed.')
 elif Registration.objects.filter(user=request.user,workshop=workshop).exists():messages.info(request,'You are already registered for this workshop.')
 elif Registration.objects.filter(workshop=workshop).count()>=workshop.seat_limit:messages.error(request,'Sorry, this workshop is full.')
 else:Registration.objects.create(user=request.user,workshop=workshop);messages.success(request,'Registration confirmed!')
 return redirect('workshops:detail',pk=pk)
@login_required
@transaction.atomic
def cancel(request,pk):
 if request.method=='POST':Registration.objects.filter(user=request.user,pk=pk).delete();messages.info(request,'Registration cancelled.')
 return redirect('accounts:dashboard')
