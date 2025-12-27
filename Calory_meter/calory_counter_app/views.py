from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from .models import *
from .forms import *
from django.db.models import Sum


def registerPage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        user_exist = CustomUserModel.objects.filter(username=username).exists()
        email_exist = CustomUserModel.objects.filter(email=email).exists()
        
        if user_exist or email_exist:
            messages.warning(request, "User Already Exist")
            return redirect('register')
        else:
            if password == confirm_password:
                user = CustomUserModel.objects.create_user(
                    username=username,
                    email=email,
                    password=password,
                )
                
                UserInfoModel.objects.create(
                    user = user
                )
                messages.success(request, "User Created Successfully")
                return redirect('login')
                
    return render(request,'auth/register.html')

def loginPage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user:
            login(request,user)
            return redirect('dashboard')
        else:
            messages.warning(request, "Invalid Credential")
        
    return render(request,'auth/login.html')

def logoutPage(request):
    logout(request)
    return redirect('login')

@login_required
def dashboardPage(request):
    from datetime import date
    today = date.today()
    get_user_bmr = UserInfoModel.objects.get(user = request.user)    
    user_bmr = get_user_bmr.bmr or 0
    
    total_consumed = ConsumedCaloryModel.objects.filter(user=request.user, date = today).aggregate(total_bmr=Sum('calory_consumed'))['total_bmr'] or 0
    
    need_today = float(user_bmr - total_consumed) or 0
    
    fontext = {
        'user_Bmr':round((user_bmr/1000),2),
        'total_consumed':round((total_consumed/1000),2),
        'need_today':round((need_today/1000),2),
    }
    
    return render(request,'dashboard/dashboard.html',fontext)


@login_required
def profilePage(request):
    get_user = UserInfoModel.objects.get(user=request.user)
    if request.method == 'POST':
        form_data = ProfileForm(request.POST, instance=get_user)
        if form_data.is_valid():
            saveData = form_data.save(commit=False)          
            
            print(saveData.name,saveData.age,saveData.gender, saveData.hieght, saveData.weight)
            
            if saveData.gender == 'Male':
                saveData.bmr = float(66.47+(13.75*saveData.weight)+(5.003*saveData.hieght)-(6.755*saveData.age))
            if saveData.gender == 'Female':
                saveData.bmr = float(655.1+(9.563*saveData.weight)+(1.850*saveData.hieght)-(4.676*saveData.age))
            
            saveData.save()
            return redirect('dashboard')
    else:
        form_data = ProfileForm(instance=get_user)
            
    fontext = {
        'form_data':form_data,
    }
            
    return render(request,'auth/edit_user.html',fontext)

@login_required
def consumedPage(request):
    if request.method == 'POST':
        form_data = ConsumedForm(request.POST)
        if form_data.is_valid():
            saveData = form_data.save(commit=False)          
            saveData.user = request.user
            
            saveData.save()
            return redirect('dashboard')
            
    else:
        form_data = ConsumedForm()
            
    fontext = {
        'form_data':form_data,
    }
            
    return render(request,'dashboard/consumed_calory.html',fontext)


