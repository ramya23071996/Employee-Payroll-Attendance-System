from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee, Attendance, Payroll
from django.http import HttpResponse
import pandas as pd
from django.template.loader import render_to_string
import io
from .forms import EmployeeForm
from xhtml2pdf import pisa  # for PDF
from django.utils import timezone
from django import forms


def home(request):
    return render(request, 'payroll/home.html')


def employee_list(request):
    employees = Employee.objects.all()
    return render(request, "payroll/employee_list.html", {"employees": employees})

def attendance_list(request):
    attendance = Attendance.objects.all().select_related('employee')
    return render(request, "payroll/attendance_list.html", {"attendance": attendance})

def export_payroll_excel(request):
    payroll = Payroll.objects.all().values()
    df = pd.DataFrame(list(payroll))
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=payroll.xlsx'
    df.to_excel(response, index=False, engine='openpyxl')
    return response

def salary_slip_pdf(request, payroll_id):
    slip = Payroll.objects.get(id=payroll_id)
    html = render_to_string("payroll/salary_slip.html", {"slip": slip})
    result = io.BytesIO()
    pisa.CreatePDF(io.BytesIO(html.encode("UTF-8")), dest=result)
    response = HttpResponse(result.getvalue(), content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename=slip_{payroll_id}.pdf'
    return response

def employee_add(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'payroll/employee_form.html', {'form': form})

def employee_edit(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'payroll/employee_form.html', {'form': form, 'is_edit': True, 'employee': employee})

def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')
    return render(request, 'payroll/employee_confirm_delete.html', {'employee': employee})

def attendance_mark(request):
    employees = Employee.objects.all()
    today = timezone.now().date()
    if request.method == 'POST':
        for emp in employees:
            is_present = request.POST.get(f'present_{emp.id}') == 'on'
            Attendance.objects.update_or_create(
                employee=emp, date=today,
                defaults={'is_present': is_present}
            )
        return redirect('attendance_list')
    return render(request, 'payroll/attendance_mark.html', {'employees': employees, 'today': today})

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['employee', 'date', 'is_present']

def attendance_edit(request, pk):
    attendance = get_object_or_404(Attendance, pk=pk)
    if request.method == 'POST':
        form = AttendanceForm(request.POST, instance=attendance)
        if form.is_valid():
            form.save()
            return redirect('attendance_list')
    else:
        form = AttendanceForm(instance=attendance)
    return render(request, 'payroll/attendance_form.html', {'form': form, 'attendance': attendance})
