from django.shortcuts import render, redirect
from .models import Person

def home(request):

    if request.method == 'POST':
        name = request.POST.get('name')

        if Person.objects.filter(name=name).exists():
            return render(request, 'members/home.html' ,{"data" : "Duplicate data present"}) 
        if name:
            Person.objects.create(name=name)

        return redirect('/')

    return render(request, 'members/home.html')


def names(request):

    people = Person.objects.all()

    return render(
        request,
        'members/names.html',
        {'people': people}
    )