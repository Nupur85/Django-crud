from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# Create your views here.


def home(request):
    query = request.GET.get('q')

    if request.method == "POST":
        name = request.POST.get('name')
        age = request.POST.get('age')
        course = request.POST.get('course')

        Student.objects.create(name=name, age=age, course=course)
        return redirect('/')

    if query:
        data = Student.objects.filter(name__icontains=query)
    else:
        data = Student.objects.all()

    return render(request, 'home.html', {'data': data})


def delete(request, id):
    data = Student.objects.get(id=id)
    data.delete()
    return redirect('/')


def edit(request, id):
    data = Student.objects.get(id=id)

    if request.method =="POST":
        data.name = request.POST.get('name')
        data.age = request.POST.get('age')
        data.course = request.POST.get('course')
        data.save()
        return redirect('/')
    return render(request, 'edit.html', {'data': data})


