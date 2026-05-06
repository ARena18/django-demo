from django.shortcuts import render
from django.http import HttpResponse
from .models import Message

# Create your views here.
def home(request):
	messages = Message.objects.all()
	output = "Messages:<br>"
	for msg in messages:
		output += msg.text + "<br>"
	return HttpResponse(output)

def about(request):
	return HttpResponse("<h1>A demo django project for Breakout 10!</h1>")
