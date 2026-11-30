from django.shortcuts import render,redirect,get_object_or_404
from django.core.paginator import Paginator,EmptyPage,PageNotAnInteger
from django.contrib import messages
from django.contrib.auth.decorators import login_required,user_passes_test
from django.db.models import Q
from django.utils import timezone
from .models import Workshop,WorkshopProposal
from .forms import WorkshopForm,ProposalForm
from registrations.models import Registration

def home(request):
 upcoming=Workshop.objects.filter(session_date__gte=timezone.localdate()).order_by('session_date','start_time')[:3]
 return render(request,'home.html',{'featured':upcoming,'workshop_count':Workshop.objects.count(),'upcoming_count':Workshop.objects.filter(session_date__gte=timezone.localdate()).count(),'proposal_count':WorkshopProposal.objects.count()})
def catalog(request):
 qs=Workshop.objects.filter(session_date__gte=timezone.localdate()).order_by('session_date','start_time')
 query=request.GET.get('q','').strip();category=request.GET.get('category','').strip()
 if query:qs=qs.filter(Q(title__icontains=query)|Q(speaker_name__icontains=query)|Q(description__icontains=query))
 if category:qs=qs.filter(category__iexact=category)
 paginator=Paginator(qs,5)
 page=paginator.get_page(request.GET.get('page'))
 categories=Workshop.objects.values_list('category',flat=True).distinct()
 return render(request,'workshops/catalog.html',{'page_obj':page,'query':query,'category':category,'categories':categories})
def detail(request,pk):
 workshop=get_object_or_404(Workshop,pk=pk)
 count=Registration.objects.filter(workshop=workshop).count()
 registered=request.user.is_authenticated and Registration.objects.filter(user=request.user,workshop=workshop).exists()
 return render(request,'workshops/detail.html',{'workshop':workshop,'registered':registered,'remaining':max(workshop.seat_limit-count,0)})
def staff_required(u):return u.is_authenticated and u.is_staff
@login_required
@user_passes_test(staff_required)
def manage(request):return render(request,'coordinator/manage.html',{'workshops':Workshop.objects.all(),'proposals':WorkshopProposal.objects.order_by('-created_at')})
@login_required
@user_passes_test(staff_required)
def workshop_create(request):
 form=WorkshopForm(request.POST or None)
 if request.method=='POST' and form.is_valid():w=form.save(commit=False);w.created_by=request.user;w.save();messages.success(request,'Workshop created.');return redirect('workshops:manage')
 return render(request,'workshops/workshop_form.html',{'form':form,'heading':'Create a workshop'})
@login_required
@user_passes_test(staff_required)
def workshop_update(request,pk):
 obj=get_object_or_404(Workshop,pk=pk);form=WorkshopForm(request.POST or None,instance=obj)
 if request.method=='POST' and form.is_valid():form.save();messages.success(request,'Workshop updated.');return redirect('workshops:manage')
 return render(request,'workshops/workshop_form.html',{'form':form,'heading':'Update workshop'})
@login_required
@user_passes_test(staff_required)
def workshop_delete(request,pk):
 obj=get_object_or_404(Workshop,pk=pk)
 if request.method=='POST':obj.delete();messages.success(request,'Workshop deleted.');return redirect('workshops:manage')
 return render(request,'workshops/delete.html',{'object':obj})
@login_required
def proposal_create(request):
 form=ProposalForm(request.POST or None)
 if request.method=='POST' and form.is_valid():p=form.save(commit=False);p.submitter=request.user;p.save();messages.success(request,'Proposal submitted for coordinator review.');return redirect('accounts:dashboard')
 return render(request,'workshops/proposal_form.html',{'form':form})
@login_required
@user_passes_test(staff_required)
def proposal_review(request,pk):
 p=get_object_or_404(WorkshopProposal,pk=pk)
 if request.method=='POST':
  status=request.POST.get('status')
  if status in ['approved','rejected']:
   p.status=status;p.save()
   if status=='approved' and not Workshop.objects.filter(title=p.title,speaker_name=p.speaker_name,session_date=p.session_date).exists():Workshop.objects.create(title=p.title,speaker_name=p.speaker_name,speaker_email=p.speaker_email,session_date=p.session_date,start_time=p.start_time,end_time=p.end_time,venue=p.venue,seat_limit=p.seat_limit,category=p.category,description=p.description,created_by=request.user)
   messages.success(request,'Proposal reviewed. Approved proposals are published.');return redirect('workshops:manage')
 return render(request,'workshops/proposal_review.html',{'proposal':p})
