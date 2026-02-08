from django.shortcuts import redirect, render
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

# Create your views here.

def index(request):
    return HttpResponse('index page')

#=====user registraction=========

def user_register(request):
    
    print(request)

    if request.method == 'POST':
        print(request.POST) 
        
        username   = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name  = request.POST.get('last_name')
        email      = request.POST.get('email')
        password   = request.POST.get('password')
        
        user = User.objects.create_user(
            username   = username,
            first_name = first_name,
            last_name  = last_name,
            email      = email,
            password   = password
        )
        print(user)

        return redirect('user_login')
    return render(request,'register.html')
    

#=====user login=========


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('view_user') 
        
    return render(request, 'login.html')

#=====View users=========    
    
    
def view_user(request):
    users = User.objects.all()
    print(users)
    return render(request, 'view_user.html' ,{'users':users})

#=====Edit users=========


def edit_user(request,id):
    user = User.objects.get(id=id)
    
    if request.method == 'POST':
        user.username   = request.POST.get('username')
        user.email      = request.POST.get('email')
        user.save()
        return redirect('view_user') 
    return render(request, 'edit_user.html' ,{'user':user})

#=====Delete User=========

def delete_user(request ,id):
    users = User.objects.get(id=id)
    users.delete()
    return redirect('view_user') 
    
        
    
        
        
    
    
    
     