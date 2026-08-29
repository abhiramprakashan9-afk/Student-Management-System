from django.shortcuts import render,redirect
from django.http import *
from .models import *
from django.contrib.auth import *
# from forms import *
from django.contrib import messages

# Create your views here.

def home(request):
    return render(request,"home.html")

def register(request):
    if request.method=='POST':
        a=request.POST["firstname"]
        b=request.POST["lastname"]
        c=request.POST["email"]
        d=request.POST["user_name"]
        e=request.POST["password"]
        f=request.POST["address"]
        g=request.POST["ph_no"]
        h=request.POST["guardian"]
        course_id = request.POST.get('course')
        course = Course.objects.get(id=course_id) if course_id else None
        x=User.objects.create_user(first_name=a,last_name=b,email=c,username=d,password=e,usertype="Student",is_active=False)
        x.save()
        z=Student.objects.create(student_id=x,course=course,address=f,ph_no=g,guardian=h)
        z.save()
        messages.success(request, "Registration successful!")
        return redirect('login')
    else:
        return render(request,"register.html", {'courses': Course.objects.all()})
    
def logins(request):
    if request.method=="POST":
        u=request.POST["user_name"]
        p=request.POST["password"]
        x=authenticate(username=u,password=p)
        if x is not None and x.is_superuser==1:
            return redirect(admins)
        elif x is not None and x.is_staff==1:
            login(request,x)
            request.session['teacher']=x.id
            return redirect(teacherhome)
        elif x is not None and x.is_active==1:
            login(request,x)
            request.session['student']=x.id
            return redirect(studenthome)
        else:
            return render(request, 'login.html', {'error': 'Invalid login credentials'})
            
    else:
        return render(request,'login.html')
    
def admins(request):
    student_count = Student.objects.count()
    active_student_count = Student.objects.filter(student_id__is_active=True).count()
    teacher_count = Teacher.objects.count()
    active_teacher_count = Teacher.objects.filter(course__isnull=False).count()
    course_count = Course.objects.count()
    context = {
        'student_count': student_count,
        'active_student_count': active_student_count,
        'teacher_count': teacher_count,
        'active_teacher_count': active_teacher_count,
        'course_count': course_count,
    }
    return render(request,'admin.html', context)

def teacherhome(request):
    teacher = Teacher.objects.filter(teacher_id=request.user).first()
    return render(request,'teacher.html', {'teacher': teacher})

def studenthome(request):
    student = Student.objects.filter(student_id=request.user).first()
    return render(request,'student.html', {'student': student})

def selectcourse(request):
    student = Student.objects.filter(student_id=request.user).first()
    courses = Course.objects.all()
    if request.method == 'POST':
        course_id = request.POST.get('course')
        if student:
            student.course = Course.objects.get(id=course_id) if course_id else None
            student.save()
            messages.success(request, 'Course selected successfully!')
            return redirect('student')
    return render(request, 'selectcourse.html', {'student': student, 'courses': courses})
     
def addcourse(request):
    if request.method == 'POST':
        title = request.POST['title']
        code = request.POST['code']
        # description = request.POST.get('description', '')
        Course.objects.create(title=title, code=code)
        # messages.success(request, 'Course created successfully!')
        return redirect('addcourse')
    return render(request, 'addcourse.html')


def allocateteacher(request):
    teachers = Teacher.objects.select_related('teacher_id', 'course').all()
    courses = Course.objects.all()
    if request.method == 'POST':
        teacher_id = request.POST.get('teacher')
        course_id = request.POST.get('course')
        if teacher_id:
            teacher = Teacher.objects.get(id=teacher_id)
            teacher.course = Course.objects.get(id=course_id) if course_id else None
            teacher.save()
            messages.success(request, 'Course assigned to teacher successfully!')
        return redirect('allocateteacher')
    return render(request, 'allocateteacher.html', {'teachers': teachers, 'courses': courses})


# Removed: allocatestudent - Students now select courses themselves
# def allocatestudent(request):
#     # Only show students who are approved (is_active=True)
#     students = Student.objects.select_related('student_id', 'course').filter(student_id__is_active=True)
#     courses = Course.objects.all()
#     if request.method == 'POST':
#         student_id = request.POST.get('student')
#         course_id = request.POST.get('course')
#         if student_id:
#             student = Student.objects.get(id=student_id)
#             # Check if student is approved before assigning course
#             if student.student_id.is_active:
#                 student.course = Course.objects.get(id=course_id) if course_id else None
#                 student.save()
#                 messages.success(request, 'Course assigned to student successfully!')
#             else:
#                 messages.error(request, 'Cannot assign course to unapproved student!')
#         return redirect('allocatestudent')
#     return render(request, 'allocatestudent.html', {'students': students, 'courses': courses})


# def viewcourse(request):
#     x = Course.objects.all()
#     return render(request, 'viewcourse.html', {'view': x})


def addteacher(request):
    if request.method=='POST':
        a=request.POST["firstname"]
        b=request.POST["lastname"]
        c=request.POST["email"]
        d=request.POST["user_name"]
        e=request.POST["password"]
        f=request.POST["address"]
        g=request.POST["ph_no"]
        h=request.POST["salary"]
        i=request.POST["experience"]
        course_id = request.POST.get('course')
        course = Course.objects.get(id=course_id) if course_id else None
        x=User.objects.create_user(first_name=a,last_name=b,email=c,username=d,password=e,usertype="Teacher",is_active=True,is_staff=True)
        x.save()
        z=Teacher.objects.create(teacher_id=x,course=course,address=f,ph_no=g,salary=h,experience=i)
        z.save()
        messages.success(request, 'Teacher created successfully!')
        return redirect('addteacher')
    else:
        return render(request,"addteacher.html", {'courses': Course.objects.all()})
    
def viewteacher(request):
    x=Teacher.objects.all()
    active_teacher_count = Teacher.objects.filter(course__isnull=False).count()
    return render(request,"viewteacher.html",{'view':x, 'active_teacher_count':active_teacher_count})

def deleteteacher(request,id):
    x=Teacher.objects.get(id=id)
    z=x.teacher_id.id
    x.delete()
    y=User.objects.get(id=z)
    y.delete()
    return redirect(viewteacher)

def viewstudent(request):
    x=Student.objects.all()
    active_count = Student.objects.filter(student_id__is_active=True).count()
    return render(request,"viewstudent.html",{'view':x, 'active_count':active_count})

def viewstudentt(request):
    teacher = Teacher.objects.select_related('teacher_id', 'course').filter(teacher_id=request.user).first()
    students = Student.objects.select_related('student_id', 'course').all()

    if teacher and teacher.course:
        students = students.filter(course=teacher.course)
    else:
        students = students.none()

    active_count = students.filter(student_id__is_active=True).count()
    return render(request, "viewstudentt.html", {'view': students, 'active_count': active_count})
    # x=Student.objects.all()
    # return render(request,"viewstudentt.html",{'view':x})

def deletestudent(request,id):
    x=Student.objects.get(id=id)
    z=x.student_id.id
    x.delete()
    y=User.objects.get(id=z)
    y.delete()
    return redirect(viewstudent)

def approve(request,id):
    x=Student.objects.get(id=id)
    x.student_id.is_active=True
    x.student_id.save()
    return redirect(viewstudent)

def logouts(request):
    if "student" in request.session:
        del request.session["student"]
    else:
        if "teacher" in request.session:
            del request.session["teacher"]
    logout(request)
    return redirect(logins)

def editteacher(request):
    x=request.session.get("teacher")
    z=Teacher.objects.get(teacher_id_id=x)
    u=User.objects.get(id=x)
    return render(request,"editteacher.html",{"a":z,"b":u, "courses": Course.objects.all()})

def updateteacher(request,id):
    if request.method=="POST":
        z=Teacher.objects.get(id=id)
        x=z.teacher_id_id
        u=User.objects.get(id=x)
        u.first_name=request.POST["firstname"]
        u.last_name=request.POST["lastname"]
        u.email=request.POST["email"]
        u.username=request.POST["user_name"]
        u.save()
        course_id = request.POST.get('course')
        z.course = Course.objects.get(id=course_id) if course_id else None
        z.address=request.POST["address"]
        z.ph_no=request.POST["ph_no"]
        z.salary=request.POST["salary"]
        z.experience=request.POST["experience"]
        z.save()
        messages.success(request, "Teacher details updated successfully!")
        return redirect(teacherhome)


def editstudent(request):
    x=request.session.get("student")
    z=Student.objects.get(student_id_id=x)
    u=User.objects.get(id=x)
    return render(request,"editstudent.html",{"a":z,"b":u, "courses": Course.objects.all()})

def updatestudent(request,id):
    if request.method=="POST":
        z=Student.objects.get(id=id)
        x=z.student_id_id
        u=User.objects.get(id=x)
        u.first_name=request.POST["firstname"]
        u.last_name=request.POST["lastname"]
        u.email=request.POST["email"]
        u.username=request.POST["user_name"]
        u.save()
        course_id = request.POST.get('course')
        z.course = Course.objects.get(id=course_id) if course_id else None
        z.address=request.POST["address"]
        z.ph_no=request.POST["ph_no"]
        z.guardian=request.POST["guardian"]
        z.save()
        messages.success(request, "Student details updated successfully!")
        return redirect(studenthome)