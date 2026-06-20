from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
# Create your views here.
def login_view(request):
    if request.method=='POST':
        a=request.POST.get('username')
        b=request.POST.get('password')
        c=authenticate(username=a,password=b)
        if c:
            login(request,c)
            return redirect('dashboard')
        else:
            return redirect('login')
    return render(request, 'login.html')

def register_view(request):
    if request.method=='POST':
        a=request.POST.get('email')
        b=request.POST.get('username')
        c=request.POST.get('password')
        User.objects.create_user(username=b,email=a,password=c)
        return redirect('login')
    return render(request, 'register.html')
def dashboard(request):
    return render(request,'dashboard.html')