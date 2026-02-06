from django.urls import path
from.import views


urlpatterns=[
    path('',views.INTERFACE,name='interface'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('home/', views.home_view, name='home'),
    path('course_view/',views.course_view,name='course_view'),
    path('course_add/',views.course_add,name='course_add'),
    path('course/<int:id>/', views.course_detail, name='course_details'),
    path('courses/', views.course_view, name='course_list'),
    path('delete/<int:id>/', views.delete_course, name='delete'),
    path('manage-courses/', views.manage_courses, name='manage_courses'),
    path('delete-course/<int:id>/', views.delete_course, name='delete_course'),
    path('teacher_register/', views.teacher_register, name="teacher_register"),
    path('student/register/', views.student_register, name='student_register'),
    path("teacher/login/", views.teacher_login, name="teacher_login"),
    path("student/", views.student_login, name="student_login"),
    path("dashboard/", views.student_dashboard, name="student_dashboard"),
    path("teacher_dashboard/", views.teacher_dashboard, name="teacher_dashboard"),
    path('logout_view/',views.logout_view,name='logout_view'),
    path('admin_dashboard/',views. admin_dashboard, name="admin_dashboard"),
    path('admin_login/',views.admin_login, name="admin_login"),
    path('course_in/',views.course_in, name="course_in"),
    path('course_del/<int:id>/',views.course_delete,name='remove'),
    path('teacher_in/',views.teacher_in, name='teacher_in'),
    path("teacher/<int:id>/delete/", views.teacher_delete, name="Delete"),
    path("block/<int:id>/block/", views.block_teacher, name="block_teacher"),
    path("unblock/<int:id>/unblock/", views.unblock_teacher, name="unblock_teacher"),
    path("student_in/",views.student_in, name='student_in'),
    path("student/<int:id>/delete/", views.student_delete, name="Delete"),
    path("unblock/<int:id>/block/", views.block_student, name="block_student"),
    path("block/<int:id>/unblock/", views.unblock_student, name="unblock_student"),
    
    

    
]
    



