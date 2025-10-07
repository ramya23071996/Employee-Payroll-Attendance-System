from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    designation = models.CharField(max_length=50)
    basic_salary = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.name} - {self.designation}"

class Attendance(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    date = models.DateField()
    is_present = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.employee} - {self.date}"

class Payroll(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    month = models.CharField(max_length=7)  # e.g. "2025-10"
    total_present = models.PositiveIntegerField(default=0)
    net_salary = models.DecimalField(max_digits=10, decimal_places=2)
    pdf_file = models.FileField(upload_to='payroll/', null=True, blank=True)
