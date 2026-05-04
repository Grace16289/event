from django.shortcuts import render,redirect
from.forms import EventVideoForm, UserForm
from django.contrib.auth import authenticate,login
from django.http import HttpResponseRedirect,HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.urls import reverse
from.models import EventVideo

def UploadVideo(request):
    form=EventVideoForm()
    if request.method=="POST":
        form=EventVideoForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect("index")
        else:
            form=EventVideoForm()
    return render(request,'event/uploadvideo.html',{'form':form})


def displayVideo(request):
    videos=EventVideo.objects.all().order_by('-event_date')
    return render(request,'event/displayVideo.html',{'videos':videos})


def search_view(request):
    query=request.GET.get('q')
    results=[]
    if query:
        results=EventVideo.objects.filter(event_name=query)
    return render(request,'event/search_view.html',{'results':results,'query':query})

def index(request):
    return render (request,'event/index.html')
 
def register(request):
    registered=False
    if request.method=="POST":
        form=UserForm(data=request.POST)
        if form.is_valid():
            user=form.save()
            user.set_password(user.password)
            user.save()
            registerd=True
        else:
            print(forms.errors)
    else:
        form=UserForm()
    return render(request,'event/registerd.html',{'form':form,'registerd':registered})
        
    
def user_login(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(username=username,password=password)

        if user:
            if user.is_active:
                login(request,user)
                return HttpResponseRedirect(reverse("index"))
            
            else :
                return HttpResponse("your is shop disable")
        else:
            print("invalid login in detail:{0},{1}".format(username,password))
            return HttpResponse("invalid login details supplied")
    else:
        return render(request,"event/login.html",{})


@login_required
def restricted(request):
    return HttpResponse("since you are not login,you cannot see this page")

@login_required
def user_logout(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))
      
          
