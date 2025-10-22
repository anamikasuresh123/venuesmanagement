from django.urls import path

from .views import *

urlpatterns = [
     path('', LoginView.as_view(), name='login'),
     path('managedepartment',Managedepartment.as_view(), name='managedepartment'),
     
     path('view_faculty', View_faculty.as_view(), name='view_faculty'),
     path('view_venues', View_venues.as_view(), name='view_venues'),
     path('add_venues', Add_venues.as_view(), name='add_venues'),
     path('booking', Booking.as_view(), name='booking'),
     path('notificationfaculty', Notificationfaculty.as_view(), name='notificationfaculty'),
     path('view_notification', View_notification.as_view(), name='view_notification'),

     path('view_student', View_student.as_view(), name='view_student'),
     path('viewfeed_back', Viewfeed_back.as_view(), name='viewfeed_back'),
     path('view_capacity', View_capacity.as_view(), name='view_capacity'),
     # path('add_capacity', Add_capacity.as_view(), name='add_capacity'),
     path('view_venues', View_venues.as_view(), name='view_venues'),
     path('Homepage', Homepage.as_view(), name='Homepage'),
     path('add_faculty/', Add_faculty.as_view(), name='add_faculty'),
     path('view_events', View_events.as_view(), name='view_events'),
     path('add_events', Add_events.as_view(), name='add_events'),
     path('DeleteDpt/<int:id>', DeleteDpt.as_view(), name='DeleteDpt'),
     path('EditDpt/<int:id>', EditDpt.as_view(), name='EditDpt'),
     path('DeleteFac/<int:id>', DeleteFac.as_view(), name='DeleteFac'),
     path('ApprovetBook/<int:id>', ApprovetBook.as_view(), name='ApprovetBook'),
     path('RejectBook/<int:id>', RejectBook.as_view(), name='RejectBook'),
     # path('Reply/<int:id>', Reply.as_view(), name='Reply'),
     path('DeleteStud/<int:id>', DeleteStud.as_view(), name='DeleteStud'),
     path('Deletevenue/<int:id>', Deletevenue.as_view(), name='Deletevenue'),
     path('DeleteEvent/<int:id>', DeleteEvent.as_view(), name='DeleteEvent'),
     path('Add_events', Add_events.as_view(), name='Add_events'),
     path('edit_events/<int:id>', EditEvent.as_view(), name='editEvent'),
     path('facultyHomepage', FacultyHomepage.as_view(), name='facultyHomepage'),
     path('view_profile', ViewProfile.as_view(), name='view_profile'),
     path('FacultyNotification', FacultyNotification.as_view(), name='FacultyNotification'),
     path('reg_student_events', StudentEvent.as_view(), name='reg_student_events'),
     path('view_student_event', ViewStudentEvent.as_view(), name='view_student_event'),
     path('notification', Notification.as_view(), name='notification'),
     path('NotificationApi', NotificationApi.as_view(), name='NotificationApi'),
     path('EventAssignApi', EventAssignApi.as_view(), name='EventAssignApi'),
     path('booking_request_venue', VenuesReq.as_view(), name='booking_request_venue'),
     path('booking_req', Bookingreq.as_view(), name='booking_req'),
     path('DeleteBook/<int:id>', DeleteBook.as_view(), name='DeleteBook'),












     path('LoginAPI/', LoginAPI.as_view()),
     path('Student_API/', Student_API.as_view()),
     path('DepartmentApi/', DepartmentApi.as_view()),
     path('FacultyApi/', FacultyApi.as_view()),
     path('EventsApi/', EventsApi.as_view()),
     path('VenuesApi/', VenuesApi.as_view()),
     # path('FeedbackApi/', FeedbackApi.as_view()),
     path('FeedbackApi/<int:id>', FeedbackApi.as_view()),
     path('ProfilesApi/<int:id>', ProfilesApi.as_view()),
     path('NotificationApi/', NotificationApi.as_view()),































  







]
