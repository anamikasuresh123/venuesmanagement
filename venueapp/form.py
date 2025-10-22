from django.forms import ModelForm
from .models import *


class DepartmentForm(ModelForm):
    class Meta:
        model=DepartmentModel
        fields=['Department']


class StudentModel(ModelForm):
    class Meta:
        model=StudentModel
        fields=['Name','Place','Email','phone','Img']  

class FacultyForm(ModelForm):
    class Meta:
        model=FacultyModel
        fields=['FullNamee','Email','Designation','Phone', 'DEPARTMENTID']  

class VenuesForm(ModelForm):
    class Meta:
        model=VenuesModel
        fields=['VenueName','Capacity','Facilities']  

class BookingForm(ModelForm):
    class Meta:
        model=BookingModal
        fields=['Description','Status','Date',]


class NotificationForm(ModelForm):
    class Meta:
        model=NotificationModel
        fields=['Notification','FACULTYID'] 

class FeedbackForm(ModelForm):
    class Meta:
        model=FeedbackModel
        fields=['Feedback','Rating']  

class EventForm(ModelForm):
    class Meta:
        model=EventModel
        fields=['Event','Description','Status','Date','VENUEID'] 
        
  

class EventAssignForm(ModelForm):
    class Meta:
        model=EventAssignModel
        fields=['STUDENT','EVENT']          
        
class Notification1Form(ModelForm):
    class Meta:
        model=NotificationModel
        fields=['Notification']  

class VenuereqForm(ModelForm):
    class Meta:
        model=BookingModal
        fields=['Date','Description','VENUE']    


# class ReplyForm(ModelForm):
#     class Meta:
#         model=EventAssignModel
#         fields=['Reply']          
                                  
