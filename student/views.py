from django.shortcuts import render, redirect, get_object_or_404
from .models import UserDetails, Course
from .forms import StudentForms, CourseForm
from django.contrib import messages


# View to list all students
def list_students(request):
    details = UserDetails.objects.all()  # Get all user details
    success_msg = messages.get_messages(request)  # Get success messages
    if request.method == "POST":  # If the request method is POST
        name = request.POST.get("search-student")  # Get the student name from the form
        if name != "":  # If the name is not empty
            details = UserDetails.objects.filter(name__icontains=name)  # Filter user details by name
    return render(request, "student/displayStudents.html", {"details": details, "msg": success_msg})


# View to list all courses
def list_courses(request):
    course = Course.objects.all()  # Get all courses
    if request.method == "POST":  # If the request method is POST
        name = request.POST.get("search-course")  # Get the course name from the form
        if name != "":  # If the name is not empty
            course = Course.objects.filter(coursename__icontains=name)  # Filter courses by name
    return render(request, "student/displayCourses.html", {"courses": course})


# View to add a new course
def add_course(request):
    print("helloworld")
    error = ""
    if request.method == "POST":  # If the request method is POST
        form = CourseForm(request.POST)  # Get the form data
        if form.is_valid():  # If the form is valid
            coursename = form.cleaned_data.get("coursename")  # Get the coursename from the form
            course_details = Course.objects.filter(
                coursename__iexact=coursename)  # Check if course with same name already exists
            if course_details:  # If the course with same name already exists
                error = "Course with the same name already exists!"  # Set error message
                print("error")
                messages.error(request, error)  # Add error message
            else:
                form.save()  # Save the form data
                messages.success(request, "Course added successfully!")  # Add success message
                return redirect("listcourses")  # Redirect to the list of courses
        else:
            messages.error(request,
                           "Invalid form data. Please check the fields.")  # Add error message for invalid form data

    # If the request method is not POST or if form is invalid, render the add course form
    return render(request, "student/addCourses.html", {"form": CourseForm(), "error": error})


# View to add a new student
def add_student(request):
    error = ""
    if request.method == "POST":  # If the request method is POST
        form = StudentForms(request.POST)  # Get the form data
        email = request.POST.get("email")  # Get the email from the form
        email_details = UserDetails.objects.filter(email__icontains=email)  # Check if email already exists
        phone = request.POST.get("phone")  # Get the phone from the form
        phone_details = UserDetails.objects.filter(phone__icontains=phone)  # Check if phone already exists
        if email_details or phone_details:  # If email or phone already exists
            error = "Email or phone number already exists!"  # Set error message
        else:
            if form.is_valid():  # If the form is valid
                messages.success(request, "Saved Successfully!")  # Add success message
                form.save()  # Save the form data
                return redirect("liststudents")  # Redirect to the list of students
    courses = Course.objects.all()  # Get all courses
    return render(request, "student/addStudents.html",
                  {"courses": courses, "error": error})  # Render the add student form


# View to edit a course
def edit_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)  # Get the course by ID
    form = CourseForm(instance=course)  # Create a form instance with the course data
    if request.method == "POST":  # If the request method is POST
        form = CourseForm(request.POST, instance=course)  # Get the form data with the course instance
        if form.is_valid():  # If the form is valid
            form.save()  # Save the form data
            return redirect("listcourses")  # Redirect to the list of courses
    return render(request, "student/editCourse.html", {"form": form, "course": course})  # Render the edit course form


# View to edit a student
def edit_student(request, student_id):
    student = get_object_or_404(UserDetails, id=student_id)  # Get the student by ID
    form = StudentForms(instance=student)  # Create a form instance with the student data
    courses = Course.objects.all()  # Get all courses
    if request.method == "POST":  # If the request method is POST
        form = StudentForms(request.POST, instance=student)  # Get the form data with the student instance
        if form.is_valid():  # If the form is valid
            form.save()  # Save the form data
            return redirect("liststudents")  # Redirect to the list of students
    return render(request, "student/editStudent.html",
                  {"form": form, "student": student, "courses": courses})  # Render the edit student form


# View to delete a course
def delete_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)  # Get the course by ID
    # The code for deleting a course seems to be incomplete in the provided snippet


# View to list all students
def list_students(request):
    details = UserDetails.objects.all()  # Get all user details
    success_msg = messages.get_messages(request)  # Get success messages
    if request.method == "POST":  # If the request method is POST
        name = request.POST.get("search-student")  # Get the student name from the form
        if name != "":  # If the name is not empty
            details = UserDetails.objects.filter(name__icontains=name)  # Filter user details by name
    return render(request, "student/displayStudents.html", {"details": details, "msg": success_msg})


# View to list all courses
def list_courses(request):
    course = Course.objects.all()  # Get all courses
    if request.method == "POST":  # If the request method is POST
        name = request.POST.get("search-course")  # Get the course name from the form
        if name != "":  # If the name is not empty
            course = Course.objects.filter(coursename__icontains=name)  # Filter courses by name
    return render(request, "student/displayCourses.html", {"courses": course})


# View to add a new student
def add_student(request):
    error = ""
    if request.method == "POST":  # If the request method is POST
        form = StudentForms(request.POST)  # Get the form data
        email = request.POST.get("email")  # Get the email from the form
        email_details = UserDetails.objects.filter(email__icontains=email)  # Check if email already exists
        phone = request.POST.get("phone")  # Get the phone from the form
        phone_details = UserDetails.objects.filter(phone__icontains=phone)  # Check if phone already exists
        if email_details or phone_details:  # If email or phone already exists
            error = "Email or phone number already exists!"  # Set error message
        else:
            if form.is_valid():  # If the form is valid
                messages.success(request, "Saved Successfully!")  # Add success message
                form.save()  # Save the form data
                return redirect("liststudents")  # Redirect to the list of students
    courses = Course.objects.all()  # Get all courses
    return render(request, "student/addStudents.html",
                  {"courses": courses, "error": error})  # Render the add student form


# View to edit a course
def edit_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)  # Get the course by ID
    form = CourseForm(instance=course)  # Create a form instance with the course data
    if request.method == "POST":  # If the request method is POST
        form = CourseForm(request.POST, instance=course)  # Get the form data with the course instance
        if form.is_valid():  # If the form is valid
            form.save()  # Save the form data
            return redirect("listcourses")  # Redirect to the list of courses
    return render(request, "student/editCourse.html", {"form": form, "course": course})  # Render the edit course form


# View to edit a student
def edit_student(request, student_id):
    student = get_object_or_404(UserDetails, id=student_id)  # Get the student by ID
    form = StudentForms(instance=student)  # Create a form instance with the student data
    courses = Course.objects.all()  # Get all courses
    if request.method == "POST":  # If the request method is POST
        form = StudentForms(request.POST, instance=student)  # Get the form data with the student instance
        if form.is_valid():  # If the form is valid
            form.save()  # Save the form data
            return redirect("liststudents")  # Redirect to the list of students
    return render(request, "student/editStudent.html",
                  {"form": form, "student": student, "courses": courses})  # Render the edit student form


# View to delete a course
def delete_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)  # Get the course by ID
    course.delete()  # Delete the course
    return redirect("listcourses")  # Redirect to the list of courses


# View to delete a student
def delete_student(request, student_id):
    student = get_object_or_404(UserDetails, id=student_id)  # Get the student by ID
    student.delete()  # Delete the student
    return redirect("liststudents")  # Redirect to the list of students


def homework(request):
    return render(request, "student/homework.html")
