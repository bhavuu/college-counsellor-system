from django.db import models

# Create your models here.

class Counsellor(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    created_at = models.DateTimeField(auto_now_add=True)

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    counsellor = models.ForeignKey(
        Counsellor,
        on_delete=models.SET_NULL,
        null=True,
        related_name="students"
    )

    created_at = models.DateTimeField(auto_now_add=True)

class Call(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    counsellor = models.ForeignKey(Counsellor, on_delete=models.CASCADE)

    duration_seconds = models.IntegerField()
    notes = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

class Payment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    created_at = models.DateTimeField(auto_now_add=True)


