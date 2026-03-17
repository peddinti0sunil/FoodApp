from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import RegisterForm
from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
# Create your views here.

def register(req):
        if req.method=="POST":
              form =RegisterForm(req.POST)
              if form.is_valid():
                    form.save()
                    username = form.cleaned_data.get('username')
                    messages.success(req,f"Welcome {username}")
                    return redirect('user_login')      
        form =RegisterForm()
        return render(req,'users/register.html',{'form':form})

def login(req):
    return HttpResponse("<h2>HELLO welcome to login</h2> ")


def user_logout(req):
      logout(req)
      return render(req,'users/logout.html')

@login_required     
def userprofile(req):
      return render(req,'users/profile.html')