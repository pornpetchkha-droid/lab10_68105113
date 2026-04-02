from django.urls import path

from . import views


urlpatterns = [
    path("", views.index),
    path("about", views.about),
    path("form/", views.form, name="form"),
    path("edit/<int:person_id>/", views.edit_person, name="edit_person"),
    path("delete/<int:person_id>/", views.delete_person, name="delete_person"),
]
