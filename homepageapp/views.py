from django.shortcuts import render,redirect
from django.contrib.auth.models import User,auth
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required


# Create your views here.
def home(request):
    return render(request,'home.html')

def loginpage(request):
    return render(request,'login.html')

def signup(request):
    return render(request,'signup.html')


@login_required(login_url='loginpage')
def about(request):
    #if request.user.is_authenticated:
    #if 'uid' in request.session:
     return render(request,'about.html')
    #else:
        #return render(request,'login.html')

def usercreate(request):
    if request.method== 'POST':
        first_name=request.POST['first_name']
        last_name=request.POST['last_name']
        username=request.POST['username']
        password=request.POST['password']
        cpassword=request.POST['cpassword']
        email=request.POST['email']
        
        if password==cpassword:
            if User.objects.filter(username=username).exists():
               messages.info(request,'This username is already exits!!!')
               return redirect('signup')
            else:
               user=User.objects.create_user(first_name=first_name,last_name=last_name,username=username,password=password,email=email)
               user.save()
               
        else:
            messages.info(request,'Password does not match!!!')
            return redirect('signup')
        return redirect('loginpage')
    return render(request,'signup.html')

def add_login(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=auth.authenticate(username=username,password=password)
        if user is not None:
            #request.session['uid']=user.id
            if user.is_staff == 1:
                login(request,user)
                return redirect('adminhome')
            else:
                auth.login(request,user)
                messages.info(request,f'Welcome {username}')
                return redirect('about')
        else:
            messages.info(request,"Inavlid username or password")
            return redirect('loginpage')
    return render(request,'login.html')

@login_required(login_url='loginpage')
def logout(request):
    #request.session['uid']=""
 #if request.user.is_authenticated:
    auth.logout(request)
    return redirect('home')

def adminhome(request):
    return render(request,'admin.html')
            
    
                
                
            
        
    


