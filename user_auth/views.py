from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
import re
import os
from base.models import ProfileImage
from django.contrib import messages


# Create your views here.
def default(request):
    return render(request,'default.html')

def login_(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        u = authenticate(username=username,password=password)

        if u:
            login(request,u)
            return redirect('home')
        else:
            return render(request,'login_.html',{'status':'Entered username or password is wrong....'})
    return render(request,'login_.html')


def register(request):
    if request.method == 'POST':
        a = request.POST['fname']
        last_name = request.POST['lname']
        email = request.POST['email']
        username = request.POST['username']
        password = request.POST['password']
        try:
            u = User.objects.get(username=username)
            return render(request,'register.html',{'status':'Username already exist,create the different username....' })
        except:
            if not pass_valid(password):
                return render(request,'register.html',{'pass':True})
            u = User.objects.create(
                first_name  = a,  
                last_name = last_name,
                email = email,
                username = username,
            )
            u.set_password(password)
            u.save()
            return redirect('login_')

    return render(request,'register.html')

def pass_valid(password):
    pattern=r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^A-Za-z0-9]).{8,}$'
    return re.match(pattern,password)

@login_required(login_url='login_')
def profile(request):
    user=request.user
    data=ProfileImage.objects.filter(user_id=user.id)
    return render(request,'profile.html',{'data':data})

@login_required(login_url='login_')
def e_f_profile(request):
    user=request.user
    data=ProfileImage.objects.filter(user_id=user.id).first()

    if request.method == 'POST':
        user.first_name = request.POST.get('fname')
        user.last_name = request.POST.get('lname')
        user.email = request.POST.get('email')
        user.save()

        image = request.FILES.get('image')

        if image:
            if data:
                if data.uimage and os.path.isfile(data.uimage.path):
                    os.remove(data.uimage.path)

                data.uimage = image
                data.save()
            else:
                ProfileImage.objects.create(
                    user=request.user,
                    uimage=image
                )

        messages.success(request, "Profile updated successfully!")

        return redirect('profile')
    return render(request,'e_f_profile.html',{'data':data})

@login_required(login_url='login_')
def logout_(request):
    logout(request)
    return redirect('default')

def forget_pass(request):
    if request.method=='POST':
        username=request.POST.get('username')
        try:
            u=User.objects.get(username=username)
            request.session['fp_user'] = u.username
            return redirect('newpass')
        except User.DoesNotExist:
            return render(request,'forget.html',{'error':True})
    return render(request,'forget.html')

def newpass(request):
    username=request.session.get('fp_user')
    if username is None:
        return redirect('forget_pass')
    user = User.objects.get(username = username)
    if request.method == 'POST':
        new_pass=request.POST.get('password')
        if pass_valid(new_pass):
            if user.check_password(new_pass):
                return render(request,'newpass.html',{'error':True})
            user.set_password(new_pass)
            user.save()

            del request.session
            return redirect('login_')
        else:
            return render(request,'newpass.html',{'pass':True})
            
    return render(request,'newpass.html')

@login_required(login_url='login_')
def resetpass(request):
    user = request.user

    if request.method == 'POST':

        if 'oldpasw' in request.POST:
            old_pass = request.POST['oldpasw']
            auth_user = authenticate(username = user.username,password = old_pass)

            if auth_user:
                return  render(request,'resetpass.html',{'new_pass':True})
            else:
                return  render(request,'resetpass.html',{'wrong':True})
            
        if 'newpasw' in request.POST:
            new_pasw = request.POST['newpasw']

            if user.check_password(new_pasw):
                return render(request,'resetpass.html',{'same':True})

            user.set_password(new_pasw)
            user.save()
            return redirect('login_')
    return render(request, 'resetpass.html')