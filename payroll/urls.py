from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('employees/', views.employee_list, name='employee_list'),
    path('attendance/', views.attendance_list, name='attendance_list'),
    path('attendance/mark/', views.attendance_mark, name='attendance_mark'),
    path('export_payroll_excel/', views.export_payroll_excel, name='export_payroll_excel'),
    path('salary_slip/<int:payroll_id>/pdf/', views.salary_slip_pdf, name='salary_slip_pdf'),
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/add/', views.employee_add, name='employee_add'),
    path('employees/<int:pk>/edit/', views.employee_edit, name='employee_edit'),
    path('attendance/<int:pk>/edit/', views.attendance_edit, name='attendance_edit'),
    path('employees/<int:pk>/delete/', views.employee_delete, name='employee_delete'),
]
