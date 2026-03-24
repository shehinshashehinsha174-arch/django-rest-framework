from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets

class BookViewSet(viewsets.ModelViewSet):
    