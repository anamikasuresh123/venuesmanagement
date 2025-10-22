from django.db import models

# Create your models here.

class LoginModel(models.Model):
    Username=models.CharField(max_length=100,null=True,blank=True)
    Password=models.CharField(max_length=100,null=True,blank=True)
    Usertype=models.CharField(max_length=100,null=True,blank=True)

class DepartmentModel(models.Model):
    Department=models.CharField(max_length=100,null=True,blank=True)

class StudentModel(models.Model):
    Name=models.CharField(max_length=100,null=True,blank=True)
    Place=models.CharField(max_length=100,null=True,blank=True)
    Email=models.CharField(max_length=100, null=True,blank=True)
    phone=models.BigIntegerField(null=True,blank=True)
    DEPARTMENTID=models.ForeignKey(DepartmentModel,on_delete=models.CASCADE,null=True,blank=True)
    LOGINID=models.ForeignKey(LoginModel,on_delete=models.CASCADE,null=True,blank=True) 
    Img=models.FileField(upload_to='studentprofile/',null=True,blank=True)

   

class FacultyModel(models.Model):
    FullNamee=models.CharField(max_length=100,null=True,blank=True)
    Email=models.CharField(max_length=100,null=True,blank=True)
    Phone=models.BigIntegerField(null=True,blank=True)
    Designation=models.CharField(max_length=100,null=True,blank=True)
    DEPARTMENTID=models.ForeignKey(DepartmentModel,on_delete=models.CASCADE,null=True,blank=True)
    LOGINID=models.ForeignKey(LoginModel,on_delete=models.CASCADE,null=True,blank=True) 

class VenuesModel(models.Model):
    VenueName=models.CharField(max_length=100,null=True,blank=True)
    Capacity=models.CharField(max_length=100,null=True,blank=True)
    Facilities=models.CharField(max_length=100,null=True,blank=True)
    

class BookingModal(models.Model):
    FACULTY=models.ForeignKey(FacultyModel,on_delete=models.CASCADE,null=True,blank=True)
    VENUE=models.ForeignKey(VenuesModel,on_delete=models.CASCADE,null=True,blank=True)
    Description=models.CharField(max_length=100,null=True,blank=True)
    Status=models.CharField(max_length=100,null=True,blank=True)
    Date=models.DateField(null=True,blank=True)

class NotificationModel(models.Model):
    Notification=models.CharField(max_length=100,null=True,blank=True)
    Date=models.DateField(auto_now_add=True,null=True,blank=True)
    FACULTYID=models.ForeignKey(FacultyModel,on_delete=models.CASCADE,null=True,blank=True)

class FeedbackModel(models.Model):
    Feedback=models.CharField(max_length=100,null=True,blank=True)
    Date=models.DateField(auto_now_add=True, null=True,blank=True)
    Rating=models.FloatField(max_length=100,null=True,blank=True)
    STUDENTID=models.ForeignKey(StudentModel,on_delete=models.CASCADE,null=True,blank=True) 
   


class EventModel(models.Model):
    Event=models.CharField(max_length=100,null=True,blank=True)
    Description=models.CharField(max_length=100,null=True,blank=True)
    Status=models.CharField(max_length=100,null=True,blank=True)
    Date=models.DateTimeField(null=True,blank=True)
    VENUEID=models.ForeignKey(VenuesModel,on_delete=models.CASCADE,null=True,blank=True)
  



    
    

class EventAssignModel(models.Model):
     EVENT=models.ForeignKey(EventModel,on_delete=models.CASCADE,null=True,blank=True)
     STUDENT=models.ForeignKey(StudentModel,on_delete=models.CASCADE,null=True,blank=True) 
     

