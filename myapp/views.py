from django.shortcuts import render, redirect
from.models import Student
from .forms import StudentForm
# Create your views here.
def myapp(request):
    students = Student.objects.all()
    form  = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('/')
    return render(request,'index.html',{'student':students,'form':form})

def edit_student(request,id):
    student = Student.objects.get(id=id)
    form = StudentForm(request.POST or None , instance = student)
    if form.is_valid():
        form.save()
        return redirect('/')
    return render(request,'index.html',{'form':form,})    
def delete_student(request,id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('/')
def search_student(request):
    query = request.GET.get('q')

    if query:
        students = Student.objects.filter(name__icontains=query)
    else:
        students = Student.objects.all()

    return render(request, 'index.html', {'students': students})
