from django.contrib import admin
from .models import Student
# Register your models here.

class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age', 'course')  
    search_fields = ('name', 'course')               
    list_filter = ('course',)                        
    ordering = ('name',)                            

admin.site.register(Student, StudentAdmin)