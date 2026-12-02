from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Student


# READ - list all students
def home(request):
    students = Student.objects.all().order_by("id")
    return render(request, "students/home.html", {"students": students})


# CREATE - add a new student
def add(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        if name and email:
            Student.objects.create(name=name, email=email)
            return redirect("home")
    return render(request, "students/add.html")


# UPDATE - modify an existing student
def update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        if name and email:
            student.name = name
            student.email = email
            student.save()
            return redirect("home")
    return render(request, "students/update.html", {"student": student})


# DELETE - remove a student
@require_POST
def delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect("home")
