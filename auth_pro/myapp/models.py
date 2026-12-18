from django.db import models

# Create your models here.
class student(models.Model):
    name=models.CharField(max_length=20)

    def __str__(self):
        return self.name


class address(models.Model):
    s=models.OneToOneField(student,on_delete=models.CASCADE)
    city=models.CharField(max_length=20)
    state=models.CharField(max_length=20)


class skills(models.Model):
    course=models.CharField(max_length=50)

    def __str__(self):
        return self.course


class candidate(models.Model):
    s=models.ManyToManyField(skills)
    name=models.CharField(max_length=20)
    skills=models.CharField(max_length=20)


class author(models.Model):
    name=models.CharField(max_length=50)

    def __str__(self):
        return self.name

class book(models.Model):
    title=models.CharField(max_length=100)
    author=models.ForeignKey(author,on_delete=models.CASCADE)

    def __str__(self):
            return self.title


class parent(models.Model):
    p_name=models.CharField(max_length=10)
    p_prop=models.CharField(max_length=10)

    class Meta:
        abstract=True

class child1(parent):
    c1_name=models.CharField(max_length=10)

    def __str__(self):
        return self.c1_name


class child2(parent):
    c2_name=models.CharField(max_length=10)

    def __str__(self):
        return self.c2_name


class Person(models.Model):
    first_name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)

    class Meta:
        abstract=True


class Employee(Person): 
    employee_id = models.CharField(max_length=20)


class Manager(Employee): 
    title = models.CharField(max_length=100)


class scrum(models.Model):
    task_name=models.CharField(max_length=20)
    time=models.CharField(max_length=20)

    def __str__(self):
        return self.task_name

class daily_plan(scrum):
    class Meta:
        proxy=True
   