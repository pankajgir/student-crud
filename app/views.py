from django.shortcuts import render, get_object_or_404,redirect
from .models import Student
from .forms import studentform


def student_list(request):
    students=Student.objects.all()
    return render(request,'student-list.html',{'students':students})

def student_create(request):
    form=studentform()
    if request.method=='POST':
        form=studentform(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'student_success.html')
    return render(request,'student_form.html',{'form':form})

def student_details(request,pk):
    student=get_object_or_404(Student,pk=pk)
    return render(request,'student-detail.html',{'student':student})

def student_edit(request,pk):
    student=get_object_or_404(Student,pk=pk)
    if request.method == 'POST':
        form = studentform(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student-list')
    else:
        form = studentform(instance=student)
    return render(request,'student_form.html',{'form': form})

def student_delete(request,pk):
    student=get_object_or_404(Student,pk=pk)
    if request.method =='POST':
        student.delete()
        return redirect('student-list')
    return render(request,'student_confirm_delete.html',{'student':student})
    

    


