from django.contrib import admin
from .models import student,address,skills,candidate,author,book,child1,child2,Manager,scrum,daily_plan
# Register your models here.
admin.site.register([student,address,skills,candidate,author,book,child1,child2,Manager,scrum,daily_plan])