from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # ربط التطبيقات
    path('core/', include('core.urls')),             # إدارة المستخدمين والصلاحيات
    path('patients/', include('patients.urls')),     # المرضى
    path('doctors/', include('doctors.urls')),       # الأطباء
    path('services/', include('services.urls')),     # الخدمات
    path('appointments/', include('appointments.urls')),  # المواعيد
]