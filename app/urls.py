from django.urls import path
from .import views

urlpatterns = [
    path('',views.homepage,name='homepage'),
    path('loginpage',views.loginpage,name='loginpage'),
    path('student',views.student,name='student'),
    path('teacher',views.teacher,name='teacher'),
    path('add_teacher',views.add_teacher,name='add_teacher'),
    path('add_student',views.add_student,name='add_student'),
    path('login1',views.login1,name='login1'),
    path('admin_view',views.admin_view,name='admin_view'),
    path('T_admin',views.T_admin,name='T_admin'),
    path('S_admin',views.S_admin,name='S_admin'),
    path('logout',views.logout,name='logout'),
    path('approvedisapprove',views.approvedisapprove,name='approvedisapprove'),
    path('approve/<int:k>',views.approve,name='approve'),
    path('disapprove/<int:k>',views.disapprove,name='disapprove'),
    path('reset_password',views.reset_password,name='reset_password')
]