from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import logout
from django.contrib.auth.models import User
from .forms import SignupForm,ProfileForm,UserUpdateForm
from .models import Profile
from registrations.models import Registration
from workshops.models import WorkshopProposal

def signup(request):
 if request.user.is_authenticated:return redirect('accounts:dashboard')
 form=SignupForm(request.POST or None)
 photo_form=ProfileForm(request.POST or None,request.FILES or None)
 if request.method=='POST':
  if form.is_valid() and photo_form.is_valid():
   user=form.save();user.email=form.cleaned_data['email'];user.save()
   profile,created=Profile.objects.get_or_create(user=user)
   if photo_form.cleaned_data.get('photo'): profile.photo=photo_form.cleaned_data['photo'];profile.save()
   login(request,user);messages.success(request,'Welcome to NEXUS. Your account is ready.');return redirect('accounts:dashboard')
  if photo_form.errors: form.add_error(None,photo_form.errors)
 return render(request,'accounts/signup.html',{'form':form})
def login_view(request):
 if request.user.is_authenticated:return redirect('accounts:dashboard')
 form=AuthenticationForm(request,data=request.POST or None)
 if request.method=='POST' and form.is_valid(): login(request,form.get_user());messages.success(request,'Welcome back.');return redirect('accounts:dashboard')
 return render(request,'accounts/login.html',{'form':form})
def logout_view(request):
 if request.method=='POST':logout(request);messages.info(request,'You have been logged out.')
 return redirect('home')
@login_required
def dashboard(request):
 profile,created=Profile.objects.get_or_create(user=request.user)
 regs=Registration.objects.filter(user=request.user).select_related('workshop').order_by('-created_at')
 proposals=WorkshopProposal.objects.filter(submitter=request.user).order_by('-created_at')
 return render(request,'accounts/dashboard.html',{'profile':profile,'registrations':regs,'proposals':proposals})
@login_required
def profile_edit(request):
 profile,created=Profile.objects.get_or_create(user=request.user)
 uf=UserUpdateForm(request.POST or None,instance=request.user);pf=ProfileForm(request.POST or None,request.FILES or None,instance=profile)
 if request.method=='POST' and uf.is_valid() and pf.is_valid():uf.save();pf.save();messages.success(request,'Profile updated.');return redirect('accounts:dashboard')
 return render(request,'accounts/profile_edit.html',{'uf':uf,'pf':pf})
