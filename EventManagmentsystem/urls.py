from django.urls import path 
from . import views


app_name="events"

urlpatterns = [

    path("", views.home, name="home"),
    path("add", views.addEvent, name="add"),
    path("events", views.displayEvents, name="display")

]