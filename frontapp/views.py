from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from . import models

# Create your views here.
def signup(request):
    if request.method=="POST":
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        print(username,email,password)# just to check in terminal
        my_user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        my_user.save()
        return redirect('login')
    return render(request,'signup.html')

def login_view(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        print("DEBUG CREDENTIALS:", username, password)

        user=authenticate(request,username=username,password=password)
        print("DEBUG AUTH:", user)
        if user is not None:
            login(request,user)
            return redirect('todopage')
        else:
            return render(request,'login.html', {'error':'Invalid credentials'})
    return render(request,'login.html')


def todopage(request):
    if request.method=="POST":
        title=request.POST.get('title')
        obj=models.todo(title=title, user=request.user)
        obj.save()
        return redirect('todopage')
    
    res=models.todo.objects.filter(user=request.user).order_by('-date')
    return render(request,"todopage.html",{'res':res, 'user':request.user.username}) 


def edit_todo(request, srno):
    if request.method=="POST":
        title=request.POST.get('title')
        obj=models.todo.objects.get(srno=srno)
        obj.title=title
        obj.save()
        return redirect('todopage')
    
    obj=models.todo.objects.get(srno=srno)
    return render(request,"edit_todo.html",{'edit_obj':obj,'user':request.user.username}) 


def delete_todo(request, srno):
    obj=models.todo.objects.get(srno=srno)
    obj.delete()
    return redirect('todopage')


def signout(request):
    logout(request)
    return redirect('login')