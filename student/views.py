from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Student
from .forms import StudentForm


# CREATE STUDENT
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Student added successfully!'
            )
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'student/add.html', {
        'form': form
    })

# READ
def student_list(request):

    students = Student.objects.all()

    return render(request, 'student/list.html', {
        'students': students
    })


# UPDATE STUDENT
def edit_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        form = StudentForm(request.POST, instance=student)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Student updated successfully!'
            )

            return redirect('student_list')

    else:

        form = StudentForm(instance=student)

    return render(request, 'student/edit.html', {
        'form': form,
        'student': student
    })


# DELETE STUDENT
def delete_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        student.delete()

        messages.success(
            request,
            'Student deleted successfully!'
        )
    return redirect('student_list')


