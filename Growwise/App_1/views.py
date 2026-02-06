from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from.models import Course_Details,User,Student,Teacher


def INTERFACE(request):
    return render(request,'interface.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('home') 
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')

def logout_view(request):
    logout(request)

def home_view(request):
    return render(request, 'home.html')

def course_view(request):
    courses =Course_Details.objects.all()

    return render(request,'course_list.html',{'courses':courses})


from decimal import Decimal, InvalidOperation

def course_add(request):
    if request.method == 'POST':
        title = request.POST.get('Tittle').strip()
        category = request.POST.get('category').strip()
        thumbnail = request.FILES.get('Thumbnail')
        price_input = request.POST.get('Price', '').strip()

        try:
            cprice = Decimal(price_input)
        except (InvalidOperation, TypeError):
            cprice = Decimal('0.00') 

        Course_Details.objects.create(
            Tittle=title,
            category=category,
            Price=cprice,
            Thumbnail=thumbnail
        )
        return redirect('course_view')

    return render(request, 'add_course.html')
    

def home_view(request):
    courses = Course_Details.objects.all() 
    return render(request, 'home.html', {'courses': courses})

def course_detail(request, id):
    course = get_object_or_404(Course_Details, id=id)
    return render(request, 'course_details.html', {'course': course})

def delete_course(request, id):
    course = get_object_or_404(Course_Details, id=id)
    course.delete()
    return redirect('course_view')  
def manage_courses(request):
    courses = Course_Details.objects.all()
    return render(request, 'manage.html', {'courses': courses})

def delete_course(request, id):
    course = get_object_or_404(Course_Details, id=id)
    course.delete()
    return redirect('manage_courses')


def teacher_register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        phone_number = request.POST.get("phone_number")
        profile_picture = request.FILES.get("profile_picture")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect("register_teacher")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect("register_teacher")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # --- CREATE TEACHER PROFILE ---
        Teacher.objects.create(
            user=user,
            phone_number=phone_number,
            profile_picture=profile_picture
        )

        messages.success(request, "Teacher registered successfully!")
        return redirect("teacher_login")

    return render(request, "teacher_register.html")



def student_register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email    = request.POST.get('email')
        password = request.POST.get('password')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        Student.objects.create(
            user=user,
           
        )

        messages.success(request, "Student account created!")
        return redirect('student_login')

    return render(request, 'student_register.html')

def teacher_login(request):
    if request.method == "POST":
        username = request.POST.get("username")  
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        teacher = Teacher.objects.get(user=user)
        

        if user is not None:
            if not teacher.is_blocked:
                login(request, user)
                return redirect("teacher_dashboard")
            
            else:
                messages.error(request, "User is blocked.")
                return render(request, "teacher_login.html")

        else:
            messages.error(request, "Invalid username or password.")
            return render(request, "teacher_login.html")

    return render(request, "teacher_login.html")


def student_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request,username=username, password=password)
       
        
        student = Student.objects.get(user=user)
           
        
        if student is not None:
                if student.isto_active == False:
                    login(request, user)
                    return redirect("student_dashboard")
                else:
                    messages.error(request, "User is blocked")
                    return render(request,'student_login.html')

        else:
            messages.error(request, "Invalid username or password.")
            return render(request,'student_login.html')

    return render(request, "student_login.html")

def student_dashboard(request):
    student=User.objects.get(username=request.user)
    return render(request, "student_dashboard.html",{"student":student})

def teacher_dashboard(request):
    teacher = Teacher.objects.get(user=request.user)
    return render(request, "teacher_dasboard.html", {"teacher": teacher})


def logout_view(request):
    logout(request)
    return redirect('/')

def admin_dashboard(request):
    # students = Student.objects.select_related("user")
    # teachers = Teacher.objects.select_related("user")
    # courses = Course_Details.objects.all()

    # context = {
    #     "total_students": students.count(),
    #     "total_teachers": teachers.count(),
    #     "total_courses": courses.count(),

    #     "active_teachers": teachers.filter(is_active=True).count(),
    #     "inactive_teachers": teachers.filter(is_active=False).count(),

    #     "students": students,
    #     "teachers": teachers,
    #     "courses": courses,
    # }

    return render(request, "admin_dashboard.html")

def admin_login(request):


    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        admin_user = authenticate(request, username=username, password=password)

        if admin_user is not None and admin_user.is_staff:
            login(request, admin_user)
            return redirect("admin_dashboard")  
        else:
            message = "Invalid credentials or you are not an admin."

    return render(request, "admin_login.html")

def course_in(request):
    courses = Course_Details.objects.all()
    return render(request,'course_in.html',{'courses':courses})

def course_delete(request, id):
    course = get_object_or_404(Course_Details, id=id)
    course.delete()
    return redirect("course_in")

def teacher_in(request):
    teacher = Teacher.objects.all()
    return render(request,'teacher_in.html',{'teachers':teacher})

def teacher_delete(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    teacher.delete()
    return redirect("teacher_in")

def block_teacher(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    teacher.is_blocked = True
    teacher.save()
    return redirect("teacher_in")

def unblock_teacher(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    teacher.is_blocked = False
    teacher.save()
    return redirect("teacher_in")
def student_in(request):
    student = Student.objects.all()
    return render(request,'student_in.html', {'students':student})

def block_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.isto_active = False
    student.save()
    return redirect("student_in")
def unblock_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.isto_active = True
    student.save()
    return redirect("student_in")

def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect("student_in")




