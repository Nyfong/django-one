from django.shortcuts import render
from django.http import HttpResponse
from rest_framework import generics
from .models import Task
from .serializers import TaskSerializer
def index(request):
    return HttpResponse("Hello")


#hi
class TaskListCreateView(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer