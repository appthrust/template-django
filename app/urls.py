import os
from django.http import JsonResponse, HttpResponse
from django.urls import path

def index(_request):
    return JsonResponse({'service': 'django', 'databaseConfigured': bool(os.getenv('DATABASE_URL'))})

def healthz(_request):
    return HttpResponse('ok', content_type='text/plain; charset=utf-8')

urlpatterns = [path('', index), path('healthz', healthz)]
