from django.http import HttpResponse
from django.shortcuts import *
from django.views import View

from .seializers import *

from .form import *

from .models import *

# Create your views here.

class LoginView(View):
     def get(self,request):
        return render(request,'administration/login.html')
     

     def post(self,request):
         username = request.POST.get('Username')
         password = request.POST.get('Password')
         try:
             obj=LoginModel.objects.get(Username=username, Password=password)
             request.session['user_id'] = obj.id
             if obj.Usertype == 'admin' :
                 return HttpResponse('''<script>alert("Login successful");window.location='/Homepage'</script>''')
             elif obj.Usertype == 'faculty' :
                 return HttpResponse('''<script>alert("Login successful");window.location='/facultyHomepage'</script>''')
             else:
                 return HttpResponse('''<script>alert("invalid user");window.location='/'</script>''')
             
         except LoginModel.DoesNotExist:
                  return HttpResponse('''<script>alert("invalid cradentials ");window.location='/'</script>''')
     
class Managedepartment(View):
     def get(self,request):
        c=DepartmentModel.objects.all()
        return render(request, 'administration/managedepartment.html',{'dep':c})  
     def post(self,request):
        department=request.POST.get('Department')
        obj=DepartmentModel.objects.create(Department=department)
        obj.save()
        return HttpResponse('''<script>alert("Department added successfully");window.location='/managedepartment'</script>''') 


           
class DeleteDpt(View):
    def get(self, request,id):
        try:
            user = DepartmentModel.objects.get(id=id)
            user.delete()

            return HttpResponse('''<script>alert("Department deleted successfully");window.location='/managedepartment'</script>''')
        except DepartmentModel.DoesNotExist:
            return HttpResponse('''<script>alert("Department not found");window.location='/managedepartment'</script>''')
        

class EditDpt(View):
    def get(self,request,id):
       c=DepartmentModel.objects.get(id=id)
     
       return render(request,'administration/managedepartment.html',{'dep':c}) 
    def post(sef,request,id):
        c=DepartmentModel.objects.get(id=id)
        d=DepartmentForm(request.POST,instance=c)
        if d.is_valid():
            d.save()
            return redirect('/managedepartment')  
     

      

class View_faculty(View):
      def get(self,request):
        c=FacultyModel.objects.all()
        return render(request, 'administration/view_faculty.html',{'facuality':c})
      
class DeleteFac(View):
    def get(self, request,id):
        try:
            user = FacultyModel.objects.get(id=id)
            user.delete()

            return HttpResponse('''<script>alert("Faculity deleted successfully");window.location='/view_faculty'</script>''')
        except DepartmentModel.DoesNotExist:
            return HttpResponse('''<script>alert("Facuality not found");window.location='/view_faculty'</script>''')   
    






class Add_faculty(View):
    def get(self,request):
        c = DepartmentModel.objects.all()
        return render(request, 'administration/add_faculty.html',{'dpt':c})
    def post(self,request): 
         staff=FacultyForm(request.POST)
         if staff.is_valid():
             reg=staff.save(commit=False)
             staff=LoginModel.objects.create(Username=reg.Email, Password=request.POST['password'], Usertype="faculty")
             reg.LOGINID = staff
             reg.save()
             return redirect('/view_faculty')
         

        

             
      

class View_venues(View):
     def get(self,request):
        return render(request, 'administration/view_venues.html')           



class Booking(View):
    def get(self,request):
        c = BookingModal.objects.all()
        return render(request, 'administration/booking.html',{'book':c})  

class ApprovetBook(View):
    def get(self,request,id):
        c=BookingModal.objects.get(id=id)
        c.Status = "book"
        c.save()
        return redirect('/booking') 

class RejectBook(View):
    def get(self,request,id):
        c=BookingModal.objects.get(id=id)
        c.Status= "reject"
        c.save()
        return redirect('/booking')    


class View_notification(View):
     def get(self,request):
     
        c = NotificationModel.objects.all()
        return render(request, 'administration/view_notification.html',{'notification':c})  
     
class Notificationfaculty(View):
    def get(self,request):
        c = FacultyModel.objects.all()
        return render(request, 'administration/notificationfaculty.html',{'dpt':c})
    def post(self,request): 
         c=NotificationForm(request.POST)
         if c.is_valid():
             c.save()
             return redirect('/notificationfaculty') 
         return HttpResponse('''<script>alert("sent notification");window.location='/view_faculty'</script>''')    

     
# class Reply(View):
#     def post(self,request,id):  
#         c=NotificationModel.objects.get(id=id)    
#         d=ReplyForm(request.POST,instance=c) 
#         if d.is_valid():
#             d.save()
#             return redirect('/') 


class View_student(View):  
    def get(self,request):
        c = StudentModel.objects.all()
        return render(request,'administration/view_student.html',{'stud':c}) 
    
      
class DeleteStud(View):
    def get(self, request,id):
        try:
            user = StudentModel.objects.get(id=id)
            user.delete()

            return HttpResponse('''<script>alert("Faculity deleted successfully");window.location='/view_student'</script>''')
        except DepartmentModel.DoesNotExist:
            return HttpResponse('''<script>alert("Facuality not found");window.location='/view_student'</script>''')      


class Viewfeed_back(View):  
    def get(self,request):
        c= FeedbackModel.objects.all()
        return render(request, 'administration/viewfeed_back.html',{'feed':c}) 


class View_capacity(View):  
    def get(self,request):
        return render(request, 'administration/view_capacity.html')

class View_venues(View):  
    def get(self,request):
        c = VenuesModel.objects.all()
        return render(request, 'administration/view_venues.html',{'venue':c}) 


class Add_venues(View):
     def get(self,request):
        
        return render(request, 'administration/add_venues.html')
     
     def post(self,request): 
         c=VenuesForm(request.POST)
         if c.is_valid():
             c.save()
             return redirect('/view_venues')
         
class Deletevenue(View):
    def get(self, request,id):
        try:
            user = VenuesModel.objects.get(id=id)
            user.delete()

            return HttpResponse('''<script>alert("Faculity deleted successfully");window.location='/add_venues'</script>''')
        except VenuesModel.DoesNotExist:
            return HttpResponse('''<script>alert("Facuality not found");window.location='/add_venues'</script>''')      
      
         
     



class Homepage(View):  
    def get(self,request):
        return render(request, 'administration/Homepage.html')         

class View_events(View):  
    def get(self,request):
        c = EventModel.objects.all()
        return render(request, 'administration/view_events.html',{'event':c})                            

class Add_events(View):  
    def get(self,request):
        c = VenuesModel.objects.all()
        return render(request, 'administration/add_events.html',{'add':c})  
    def post(self,request): 
         c=EventForm(request.POST)
         if c.is_valid():
             c.save()
             return redirect('/view_events') 


class DeleteEvent(View):
    def get(self, request,id):
        try:
            user = EventModel.objects.get(id=id)
            user.delete()

            return HttpResponse('''<script>alert("event deleted successfully");window.location='/view_events'</script>''')
        except DepartmentModel.DoesNotExist:
            return HttpResponse('''<script>alert("event not found");window.location='/view_events'</script>''')
        
class EditEvent(View):
    def get(self,request, id):
       c=EventModel.objects.get(id=id)
       d=VenuesModel.objects.all()
       return render(request,'administration/edit_events.html',{'edit':c, 'add':d}) 
    def post(sef,request,id):
        c=EventModel.objects.get(id=id)
        d=EventForm(request.POST,instance=c)
        if d.is_valid():
            d.save()
            return redirect('/Add_events')   
        
class FacultyHomepage(View):  
    def get(self,request):
        return render(request, 'faculty/facultyHomepage.html')  

class ViewProfile(View):  
    def get(self,request):
        c = FacultyModel.objects.get(LOGINID__id=request.session['user_id'])
        return render(request, 'faculty/view_profile.html',{'faculty':c})                
    
class FacultyNotification(View):  
    def get(self,request):
        c = NotificationModel.objects.filter(FACULTYID__LOGINID__id=request.session['user_id'])
        return render(request, 'faculty/view_notification.html',{'noti':c}) 
    
 

        
class StudentEvent(View):  
    def get(self,request):
        c = StudentModel.objects.all()
        d= EventModel.objects.all()
        print(d)
        return render(request, 'faculty/reg_student_events.html',{'stud':c,'event':d}) 
    def post(sef,request):
        c= EventAssignForm(request.POST)
        if c.is_valid():
             c.save()
             return redirect('/view_student_event')
        
class ViewStudentEvent(View):  
    def get(self,request):
        c= EventAssignModel.objects.all()
        return render(request, 'faculty/view_student_event.html',{'studevent':c})  
    
class Notification(View):  
    def get(self,request):
        c= NotificationModel.objects.all()
        return render(request, 'administration/notification.html',{'notifi':c}) 
    def post(sef,request):
        c= NotificationForm(request.POST)
        if c.is_valid():
             c.save()
             return redirect('/notification')
        
class VenuesReq(View):  
    def get(self,request):
        c= VenuesModel.objects.all()
        return render(request, 'faculty/booking_request_venue.html',{'venue':c})     
    def post(sef,request):
            c=FacultyModel.objects.get(LOGINID__id=  request.session['user_id'])
            d=VenuereqForm(request.POST)
            if d.is_valid():
                re=d.save(commit=False)
                re.FACULTY=c
                re.Status="Pending"
                re.save()
                return redirect('/booking_req') 
            
class Bookingreq(View):  
    def get(self,request):
        c= BookingModal.objects.filter(FACULTY__LOGINID__id=request.session['user_id'] )
        return render(request, 'faculty/booking_req.html',{'book':c})
      

class DeleteBook(View):
    def get(self, request,id):
        try:
            user = BookingModal.objects.get(id=id)
            user.delete()

            return HttpResponse('''<script>alert("book deleted successfully");window.location='/booking_req'</script>''')
        except DepartmentModel.DoesNotExist:
            return HttpResponse('''<script>alert("book not found");window.location='/booking_req'</script>''')             
             



 # ////////////////////////////////////////////////api////////////////////////////////////////////////////////

from django.contrib.auth.hashers import make_password
from rest_framework.views import APIView
from rest_framework.response import Response

from rest_framework import status
from rest_framework.status import(
    HTTP_200_OK,
    HTTP_400_BAD_REQUEST,
    HTTP_401_UNAUTHORIZED)







class LoginAPI(APIView):
    def post(self,request):
        print("##############", request.data)
        response_dict = {}
        
        Username = request.data.get("Username")
        password = request.data.get("Password")
        print("$$$$$$$$$$$$$",Username)

        if not Username or not password:
            response_dict["message"] = "field"
            return Response(response_dict, status=HTTP_400_BAD_REQUEST)
        
        t_user = LoginModel.objects.filter(Username=Username, Password=password).first()
        print("%%%%%%%%%%%%%%%%%%%%%", t_user)

        if not t_user:
            response_dict["message"] = "failed"
            return Response(response_dict, status=HTTP_401_UNAUTHORIZED)
        else:
            response_dict["message"] = "success"
            response_dict["login_id"] = t_user.id

            return Response(response_dict,status=HTTP_200_OK)
        



class Student_API(APIView):
    def post(self,request):
        print("###############",request.data) 


        student_serial = StudentSerializer(data=request.data)
        login_serial = LoginSerializer(data=request.data)

        data_valid =  student_serial.is_valid()
        login_valid = login_serial.is_valid()

        if data_valid and login_valid:
           login_profile = login_serial.save(Usertype='USER')

           student_serial.save(LOGINID=login_profile)
                                         
           return Response(student_serial.data, status=status.HTTP_201_CREATED)   
    


        return Response({

'        login_error': login_serial.errors if not login_valid else None,

         'user_error': student_serial.errors if not data_valid else None

       }, status=status.HTTP_400_BAD_REQUEST)
    


class DepartmentApi(APIView):
    def get(self,request):
        c=DepartmentModel.objects.all()
        ser = DepartmentSerializer(c, many=True)
        return Response(ser.data, status=HTTP_200_OK)
    
class FacultyApi(APIView):
    def get(self,request,id):
        c=FacultyModel.objects.all()
        ser = FacultySerializer(c, many=True)
        return Response(ser.data, status=HTTP_200_OK)    
    


class EventsApi(APIView):
    def get(self,request):
        c=EventModel.objects.all()
        ser = EventSerializer(c, many=True)
        print(ser.data)
        return Response(ser.data, status=HTTP_200_OK)
    
class VenuesApi(APIView):
    def get(self,request):
        c=VenuesModel.objects.all()
        ser = VenuesSerializer(c, many=True)
        print(ser.data)
        return Response(ser.data, status=HTTP_200_OK)   

    
class FeedbackApi(APIView):
    def post(self,request, id):
        d=StudentModel.objects.get(LOGINID__id = id)
        c=FeedbackSerializer(data=request.data)
        if c.is_valid():
            c.save(STUDENTID=d)
            return Response(c.data, status=status.HTTP_201_CREATED)
        return Response(c.errors, status=status.HTTP_400_BAD_REQUEST) 

# from rest_framework.parsers import MultiPartParser, FormParser, JSONParser


class ProfilesApi(APIView):
    # parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get(self, request, id):
        students = StudentModel.objects.filter(LOGINID__id=id)
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, id):
        print('-------dataaaa---------------', request.data)
        try:
            student = StudentModel.objects.get(LOGINID__id=id)
        except StudentModel.DoesNotExist:
            return Response({'error': 'Student not found'}, status=status.HTTP_404_NOT_FOUND)

        serializer = StudentSerializer(student, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Profile updated successfully', 'data': serializer.data}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
               
    
class NotificationApi(APIView):
    def get(self,request):
        c=NotificationModel.objects.all()
        ser = Notification1Serializer(c, many=True)
        return Response(ser.data, status=HTTP_200_OK)
    
class EventAssignApi(APIView):
    def get(self,request):
        c=EventAssignModel.objects.filter()
        ser = EventAssignSerializer(c, many=True)
        return Response(ser.data, status=HTTP_200_OK)    
    