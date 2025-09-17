from django.contrib import admin
from django.urls import path, include
from .views import home_view

urlpatterns = [
    path('admin/', admin.site.urls),
    

    # ربط التطبيقات
    path('', home_view, name="home"),
    path('core/', include('core.urls')),             # إدارة المستخدمين والصلاحيات
    path('patients/', include('patients.urls')),     # المرضى
    path('doctors/', include('doctors.urls')),       # الأطباء
    path('services/', include('services.urls')),     # الخدمات
    path('appointments/', include('appointments.urls')),  # المواعيد
]