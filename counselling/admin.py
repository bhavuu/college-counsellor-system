from django.contrib import admin
from .models import Counsellor,Student, Call, Payment, Lead

# Register your models here.
admin.site.register(Counsellor)
admin.site.register(Student)
admin.site.register(Call)
admin.site.register(Payment)
admin.site.register(Lead)
