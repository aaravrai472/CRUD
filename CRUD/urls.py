from django.contrib import admin
from django.urls import path
from student import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('liststudents/', views.list_students, name="liststudents"),
    path('listcourses/', views.list_courses, name="listcourses"),
    path('addstudents/', views.add_student, name='addstudents'),
    path('addcourses/', views.add_course, name='addcourses'),
    path('editcourse/<int:course_id>', views.edit_course, name='editcourse'),
    path('editstudent/<int:student_id>', views.edit_student, name='editstudent'),
    path('homework/', views.homework, name="homework"),
    path('deletecourse/<int:course_id>', views.delete_course, name='deletecourse'),
    path('deletestudent/<int:student_id>', views.delete_student, name='deletestudent'),
]
