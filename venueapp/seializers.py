from rest_framework.serializers import ModelSerializer

from rest_framework import serializers


from .models import *





class LoginSerializer(ModelSerializer):
    class Meta:
        model = LoginModel
        fields = '__all__'        

class DepartmentSerializer(ModelSerializer):
    class Meta:
        model = DepartmentModel
        fields = '__all__'

class StudentSerializer(ModelSerializer):
    class Meta:
        model = StudentModel
        fields = '__all__'        

class FacultySerializer(ModelSerializer):
    class Meta:
        model = FacultyModel
        fields = '__all__'

class VenuesSerializer(ModelSerializer):
    class Meta:
        model = VenuesModel
        fields = '__all__'        

class BookingSerializer(ModelSerializer):
    class Meta:
        model = BookingModal
        fields = '__all__'      

class NotificationSerializer(ModelSerializer):
    class Meta:
        model = BookingModal
        fields = '__all__'      

class FeedbackSerializer(ModelSerializer):
    class Meta:
        model = FeedbackModel
        fields = '__all__'      


class EventSerializer(ModelSerializer):
    case_venue=serializers.CharField(source='VENUEID.VenueName')

    class Meta:
        model = EventModel
        fields = ['Event','Description','Status','Date','case_venue']    


class EventAssignSerializer(ModelSerializer):
    event_name=serializers.CharField(source='EVENT.Event')
    event_venue=serializers.CharField(source='EVENT.VENUEID.VenueName')
    event_Date=serializers.CharField(source='EVENT.Date')
    event_Description=serializers.CharField(source='EVENT.Description')



    class Meta:
        model = EventAssignModel
        fields = ['STUDENT','EVENT','event_Description','event_Date','event_venue','event_name']                               


class Notification1Serializer(ModelSerializer):
    class Meta:
        model = NotificationModel
        fields = '__all__'                                



