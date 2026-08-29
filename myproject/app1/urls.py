from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    # path('',views.home,name="home"),
    path('register/',views.register,name="register"),
    path('',views.logins,name="login"),
    # path('login/',views.logins,name="login"),
    path('admins/',views.admins,name="admins"),
    path('teacher/',views.teacherhome,name="teacher"),
    path('student/',views.studenthome,name="student"),
    path('addteacher/',views.addteacher,name="addteacher"),
    path('addcourse/',views.addcourse,name="addcourse"),
    path('allocateteacher/',views.allocateteacher,name="allocateteacher"),
    path('selectcourse/',views.selectcourse,name="selectcourse"),
    # path('allocatestudent/',views.allocatestudent,name="allocatestudent"),
    # path('viewcourse/',views.viewcourse,name="viewcourse"),
    path('viewteacher/',views.viewteacher,name="viewteacher"),
    path('deleteteacher/<int:id>',views.deleteteacher,name="deleteteacher"),
    path('viewstudent/',views.viewstudent,name="viewstudent"),
    path('viewstudentt/',views.viewstudentt,name="viewstudentt"),
    path('deletestudent/<int:id>',views.deletestudent,name="deletestudent"),
    path('approvestudent/<int:id>',views.approve,name="approvestudent"),
    path('logout/',views.logouts,name="logout"),
    path('editteacher/',views.editteacher,name="editteacher"),
    path('updateteacher/<int:id>',views.updateteacher,name="updateteacher"),
    path('editstudent/',views.editstudent,name="editstudent"),
    path('updatestudent/<int:id>',views.updatestudent,name="updatestudent"),






]