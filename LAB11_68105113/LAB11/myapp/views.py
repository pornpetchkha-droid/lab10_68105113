from django.shortcuts import get_object_or_404, redirect, render

from .models import Person


def index(request):
    all_person = Person.objects.all()
    return render(request, "index.html", {"all_person": all_person})


def about(request):
    return render(request, "about.html")


def form(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        Person.objects.create(name=name, age=age)
        return redirect("/")
    return render(request, "form.html")


def edit_person(request, person_id):
    person = get_object_or_404(Person, id=person_id)
    if request.method == "POST":
        person.name = request.POST.get("name")
        person.age = request.POST.get("age")
        person.save()
        return redirect("/")
    return render(request, "edit.html", {"person": person})


def delete_person(request, person_id):
    person = get_object_or_404(Person, id=person_id)
    person.delete()
    return redirect("/")
