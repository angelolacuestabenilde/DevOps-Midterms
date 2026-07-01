from django.contrib import admin
from django.urls import path
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello, Docker and Git with Django!")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),  # This handles the root URL (localhost:8000)
]
