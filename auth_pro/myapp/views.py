from django.shortcuts import render,HttpResponse,redirect
from django.contrib.auth.models import User

from django.contrib.auth import authenticate,login,logout
# Create your views here.

def home(request):
    return HttpResponse("This is authentication")

def reg(request):
   return render(request,"reg.html")

def profilesave(request):
    if request.method=="POST":
        fn=request.POST["first_name"]
        ln=request.POST["last_name"]
        email=request.POST["username"]
        ps=request.POST["password"]

        u1=User.objects.create_user(first_name=fn,last_name=ln,username=email,password=ps)
        u1.save()

        return HttpResponse("Registered Successfully")
    else:
        return HttpResponse("Error")


def signin(request):
    return render(request,"signin.html")

def signcheck(request):
    if request.method=="POST":
        username=request.POST["username"]
        password=request.POST["password"]

        data=authenticate(username=username,password=password)

        if data:
            login(request,data)  #session start
            return HttpResponse("Login Successfully")
        else:
            return HttpResponse("Login Failed")
    else:
        return HttpResponse("Error")

def signout(request):
    logout(request)
    # return redirect("/signin")
    return HttpResponse("Logout Successfull")

def reset(reauest):
    return render(reauest,"reset.html")

def reset_pass(request):
    if request.method=="POST":
        us=request.POST["username"]
        op=request.POST["old_password"]
        np=request.POST["new_password"]

        data=authenticate(username=us,password=op)
        if data:
            data.set_password(np)
            data.save()

            return HttpResponse("password Reset Successfully")
        else:
            return HttpResponse("Failed") 