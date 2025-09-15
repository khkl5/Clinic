from django.http import HttpResponse

def index(request):
    return HttpResponse("صفحة المواعيد - Appointments App")