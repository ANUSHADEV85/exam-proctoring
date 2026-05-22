from django.db import models
from django.contrib.auth.models import User

# Create your models here.



class Department_table(models.Model):
    department=models.CharField(max_length=100)

class Course_table(models.Model):
    DEPARTMENT=models.ForeignKey(Department_table,on_delete=models.CASCADE)
    coursename=models.CharField(max_length=100)
    sem=models.CharField(max_length=100)

class Student_table(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    phone=models.BigIntegerField()
    pin=models.IntegerField()
    course=models.ForeignKey(Course_table,on_delete=models.CASCADE)
    place=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    dob=models.CharField(max_length=100)
    image=models.FileField()

class Staff_table(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    DEPARTMENT=models.ForeignKey(Department_table,on_delete=models.CASCADE)
    staffname=models.CharField(max_length=100)
    staffemail=models.CharField(max_length=100)
    staffphone=models.BigIntegerField()
    staffpin=models.BigIntegerField()
    qualification=models.CharField(max_length=100)
    experience=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    photo=models.FileField()
    post=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    state=models.CharField(max_length=100)



class Subject_table(models.Model):
    COURSE=models.ForeignKey(Course_table,on_delete=models.CASCADE)
    subject=models.CharField(max_length=200)
    sem=models.CharField(max_length=200)

class Assign_table(models.Model):
    STAFF=models.ForeignKey(Staff_table,on_delete=models.CASCADE)
    SUBJECT=models.ForeignKey(Subject_table,on_delete=models.CASCADE)
    date=models.DateField()


class Complaints_table(models.Model):
    complaint=models.CharField(max_length=500)
    date=models.DateField()
    reply=models.CharField(max_length=500)
    STUDENT=models.ForeignKey(Student_table,on_delete=models.CASCADE)

class Feedback_table(models.Model):
    rating=models.CharField(max_length=500)
    student = models.ForeignKey(Student_table, on_delete=models.CASCADE)
    feedback=models.CharField(max_length=600)
    date = models.DateField()


class Exam_table(models.Model):
    exam_name=models.CharField(max_length=100)
    date=models.DateField()
    fromtime=models.TimeField(null=True, blank=True)
    totime=models.TimeField(null=True, blank=True)

class time_table(models.Model):
    EXAM=models.ForeignKey(Exam_table,on_delete=models.CASCADE)
    SUBJECT=models.ForeignKey(Subject_table,on_delete=models.CASCADE)
    start_time=models.TimeField(null=True, blank=True)
    end_time=models.TimeField(null=True, blank=True)
    date=models.DateField()


class Hall_table(models.Model):
    room_number=models.IntegerField()
    block = models.CharField(max_length=50)
    totalcount=models.CharField(max_length=100)



class hall_allocation(models.Model):
    HALL_NAME=models.ForeignKey(Hall_table,on_delete=models.CASCADE)
    TIMETABLE=models.ForeignKey(time_table,on_delete=models.CASCADE)
    STAFF=models.ForeignKey(Staff_table,on_delete=models.CASCADE)
    date=models.DateField()



class Seating_table(models.Model):
    TT=models.ForeignKey(time_table,on_delete=models.CASCADE)
    HALL=models.ForeignKey(Hall_table,on_delete=models.CASCADE)
    STUDENT=models.ForeignKey(Student_table,on_delete=models.CASCADE)
    seat_number=models.CharField(max_length=100)

class note_table(models.Model):
    subject=models.ForeignKey(Assign_table,on_delete=models.CASCADE)
    file=models.FileField()
    date=models.DateField()
    STAFF=models.ForeignKey(Staff_table,on_delete=models.CASCADE)

class notification(models.Model):
    TT = models.ForeignKey(time_table, on_delete=models.CASCADE)
    file=models.FileField()
    date=models.DateField()
    Status=models.CharField(max_length=20)




class status(models.Model):
    NOTIFICATION = models.ForeignKey(notification, on_delete=models.CASCADE)
    STAFF = models.ForeignKey(Staff_table, on_delete=models.CASCADE)
    date=models.DateField()
    Status=models.CharField(max_length=200)







class Chat(models.Model):
    date=models.DateField()
    message=models.CharField(max_length=500)
    FROM=models.ForeignKey(User,on_delete=models.CASCADE,related_name='from_id')
    TO=models.ForeignKey(User,on_delete=models.CASCADE,related_name='to_id')
    time=models.CharField(max_length=100)
