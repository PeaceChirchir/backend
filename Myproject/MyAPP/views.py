from django.shortcuts import render,redirect
from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import *
from django.contrib.auth.models import User
from .forms import CustomUser,StudentForm
from django.contrib.auth import authenticate,login,logout
from .models import Person
# Create your views here.

def Home(request):
    return render(request,'MyAPP/index.html')
def StdForm(request):
    if request.method=='POST':
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=StudentForm()
        context={'form':form}
    return render(request,'MyAPP/StdForm.html',context)

    #define your logic here.
def registStudent(request):
    if request.method=='POST':

        fname=request.POST['fname']  
        sname=request.POST['sname']
        email=request.POST['email']
        regNo=request.POST['regNo']
        age=request.POST['age']

        std=Student(firstName=fname,secondName=sname,email=email,regNo=regNo,age=age)
        std.save()
        return HttpResponse('success')
    else:
         return render(request,'MyAPP/Student_form.html')
def retrieveStd(request):
    Std_data=Student.objects.all()
    context={'Std_data':Std_data}
    return render(request,'MyAPP/Std-details.html',context)  

def updatestd(request,pk):
    stud=get_object_or_404(Student,pk=pk)  
    if request.method=='POST':
        new_fname=request.POST.get('fname')    
        new_sname=request.POST.get('sname') 
        new_email=request.POST.get('email') 
        new_regNo=request.POST.get('regNo') 
        new_age=request.POST.get('age') 
        stud.firstName=new_fname
        stud.secondName=new_sname 
        stud.email=new_email
        stud.regNo=new_regNo
        stud.age=new_age
        stud.save()
        return redirect('fetch-std')
    else:
        context={'stud':stud}
    return render(request,'MyAPP/updated.html',context)
def deletestd(request,pk):
    del_std=get_object_or_404(Student,pk=pk)
    if request.method=='POST':
        del_std.delete()
        return redirect('fetch-std')
    else:
        return render(request,'MyAPP/deletestd.html')
def UserRegistration(request):
    if request.method=='POST':
        form=CustomUser(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form=CustomUser()
    context={'form':form}
    return render(request,'MyAPP/regist.html',context)

def login_view(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect ("fetch-std")
    else:
        return render (request,'MyAPP/login.html')
def logout_view(request):
    logout(request)
    return redirect('signin') 
def CreatePerson(request):
    if request.method=='POST':
        name=request.POST.get('name')
        photo=request.FILES.get('photo')
        cv=request.FILES.get('cv')
        person=Person(name=name,profile_pic=photo,cv=cv)
        person.save()
        return redirect('home')
    return render(request,'MyAPP/media.html')

