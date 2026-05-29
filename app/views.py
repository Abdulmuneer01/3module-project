from django.shortcuts import render,redirect
from .models import Teacher,Student
from django.contrib import messages
from .models import CustomUser
from django.contrib.auth import login
from django.contrib.auth import authenticate
from django.core.mail import send_mail
from django.contrib import auth
from django.db.models import Q
from django.conf import settings
import random
import re
import django.core.mail.backends
from django.contrib.auth.hashers import check_password


# Create your views here.
def homepage(request):
    return render(request,'homepage.html')

def loginpage(request):
    return render(request,'loginpage.html')

def student(request):
    return render(request,'student.html')

def teacher(request):
    return render(request,'teacher.html')

def add_teacher(request):
    if request.method == "POST":
        firstname = request.POST['fname']
        lastname = request.POST['lname']
        username = request.POST['uname']
        Age = request.POST['age']
        email = request.POST['mail']
        Phone_number = request.POST['pno']
        user_type = request.POST['text']
        sel1 = request.POST['sel']
        Image = request.FILES.get('file')

        if CustomUser.objects.filter(username=username).exists():
            messages.success(request, 'Username already exists. ')
            return redirect('teacher')
        if Teacher.objects.filter(Phone_number=Phone_number).exists():
            messages.success(request, 'Contact already exists. ')
            return redirect('teacher')
        if CustomUser.objects.filter(email=email).exists():
            messages.error(request,'Email already exists!')
            return redirect('teacher')
        
        email_pattern = (
        r'^[a-zA-Z0-9._%+-]+'
        r'@[a-zA-Z0-9.-]+'
        r'\.[a-zA-Z]{2,}$'
        )

        if not re.match(
            email_pattern,
            email
        ):

            messages.error(
                request,
                'Enter valid email address!'
            )

            return redirect('teacher')
        
        user = CustomUser.objects.create_user(
            username=username,
            first_name=firstname,
            last_name=lastname,
            email=email,
            user_type=user_type
        )
        user.save()

        teacher = Teacher(
            user=user,
            course=sel1,
            Age=Age,
            Phone_number=Phone_number,
            Image=Image
        )
        teacher.save()
        messages.success(request, 'Registration Succussful Please wait for Admin Approval')
        return redirect('teacher')
    

    return redirect('loginpage')
    
def add_student(request):
    if request.method == "POST":
        firstname = request.POST['fname']
        lastname = request.POST['lname']
        username = request.POST['uname']
        Age = request.POST['age']
        email = request.POST['mail']
        Phone_number = request.POST['pno']
        user_type = request.POST['text']
        sel1 = request.POST['sel']
        Image = request.FILES.get('file')

        if CustomUser.objects.filter(username=username).exists():
            messages.success(request, 'Username already exists. ')
            return redirect('student')
        if Teacher.objects.filter(Phone_number=Phone_number).exists():
            messages.success(request, 'Contact already exists. ')
            return redirect('student')
        if CustomUser.objects.filter(email=email).exists():
            messages.error(request,'Email already exists!')
            return redirect('student')
        
        user = CustomUser.objects.create_user(
            username=username,
            first_name=firstname,
            last_name=lastname,
            email=email,
            user_type=user_type
        )
        user.save()
        student = Student(
            user=user,
            course=sel1,
            Age=Age,
            Phone_number=Phone_number,
            Image=Image
        )
        student.save()
        messages.success(request, 'Registration Succussful Please wait for Admin Approval')
        return redirect('student')
    

    return redirect('loginpage')

def login1(request):
    if request.method=="POST":
        username=request.POST['usname']
        password=request.POST['passd']
        user=authenticate(username=username,password=password)

        if user is not None:
            if user.user_type=='1':
                login(request,user)
                return redirect('admin_view')
            elif user.user_type=='2':
                login(request,user)
                return redirect('T_admin')
            elif user.user_type=='3':
                login(request,user)
                return redirect('S_admin')
        else:
            messages.info(request,"Invalid username or password")
            return redirect('loginpage')

def admin_view(request):
    unapproved_count=CustomUser.objects.filter(status=0).count()
    count=unapproved_count-1

    return render(request,'admin.html',{'unapproved_count':count})

def S_admin(request):
    return render(request,'S_admin.html')

def T_admin(request):
    return render(request,'T_admin.html')

def logout(request):
    auth.logout(request)
    return redirect('loginpage')

def approvedisapprove(request):
    user = CustomUser.objects.filter(~Q(user_type="1"))
    unapproved_count=CustomUser.objects.filter(status=0).count()
    count=unapproved_count-1
    print(count)
    return render(request,'approvedisapprove.html',{'user_data':user,'unapproved_count':count})

def approve(request,k):
    usr = CustomUser.objects.get(id=k)
    usr.status = 1
    usr.save()

    if usr.user_type == '2':
        tea = Teacher.objects.get(user=k)
        password = str(random.randint(100000,999999))
        print(password)
        usr.set_password(password)
        usr.save()

        send_mail(
            'Admin approved',
            f'Username: {usr.username}\nPassword: {password}',
            settings.EMAIL_HOST_USER,
            [usr.email]
        )
        messages.info(request, 'Teacher approved')
    elif usr.user_type == '3':
        tea = Student.objects.get(user=k)
        password = str(random.randint(100000,999999))
        print(password)
        usr.set_password(password)
        usr.save()

        send_mail(
            'Admin approved',
            f'Username: {usr.username}\nPassword: {password}',
            settings.EMAIL_HOST_USER,
            [usr.email]
        )
        messages.info(request, 'Student approved')
    return redirect('approvedisapprove')

def disapprove(request,k):
    usr = CustomUser.objects.get(id=k)
    if usr.user_type == '2':
        Teacher.objects.filter(user=k).delete()
    elif usr.user_type == '3':
        Student.objects.filter(user=k).delete
    usr.delete()

    send_mail(
        'Admin Disapproved your Application',
        f'Appliction Rejected',
        settings.EMAIL_HOST_USER,
        [usr.email]
    )
    messages.info(request, 'User Disapproved')
    return redirect('approvedisapprove')

def reset_password(request):
    if request.method == "POST":
        current_pwd = request.POST['current_password']
        pas = request.POST['new_password']
        cpas = request.POST['confirm_password']
        usr = request.user.id
        tsr = CustomUser.objects.get(id=usr)

        if not check_password(current_pwd,tsr.password):
            messages.error(request,'Current password is incorrect!')
            return redirect('reset_password')

        if pas == cpas:
            if (len(pas) < 6 or not any(
                    char.isupper()
                    for char in pas
                )
                or not any(
                    char.isdigit()
                    for char in pas
                )
                or not any(
                    char in
                    '!@#$%^&*()_+-=[]{}|;:,.<>?/~'
                    for char in pas
                )
            ):

                messages.error(
                    request,

                    'Password must contain '
                    'minimum 6 characters, '
                    '1 capital letter, '
                    '1 number and '
                    '1 special character!'
                )

                return redirect(
                    'reset_password'
                )

            else:

                # Save new password
                tsr.set_password(pas)
                tsr.save()

                messages.success(
                    request,
                    'Password reset successful!'
                )

                return redirect(
                    'loginpage'
                )

        else:

            messages.error(
                request,
                'New password and '
                'Confirm password '
                'do not match!'
            )

            return redirect(
                'reset_password'
            )

    return render(
        request,
        'reset_password.html'
    )