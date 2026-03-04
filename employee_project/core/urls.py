from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from employees.views import EmployeeViewSet, RegisterView, LoginView, login_page, welcome_page

router = DefaultRouter()
router.register(r'employees', EmployeeViewSet, basename='employee')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)), 
    
    # Logic Endpoints (JSON)
    path('api/register/', RegisterView.as_view(), name='register'),
    path('api/login/', LoginView.as_view(), name='login_api'), 
    
    # UI Endpoint (HTML Page)
    path('login-page/', login_page, name='login_page'),
    path('welcome/', welcome_page, name='welcome'),
]