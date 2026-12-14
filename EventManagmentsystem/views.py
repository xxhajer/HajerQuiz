from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse


class Event:
    def __init__(self, name, date, location):
        self.name = name
        self.date = date
        self.location = location


events = []


def home(request):
    return render(request, "events/home.html")


def addEvent(request):
    if request.method == "POST":
        name = request.POST["name"]
        date = request.POST["date"]
        location = request.POST["location"]
        events.append(Event(name, date, location))
        return HttpResponseRedirect(reverse("events:display"))
    return render(request, "events/addEvent.html")


def displayEvents(request):
    return render(request, "events/displayEvents.html", {"events": events})