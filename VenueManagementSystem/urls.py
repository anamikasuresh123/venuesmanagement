
from django.contrib import admin
from django.urls import include, path
from django.conf.urls.static import static

from VenueManagementSystem import settings

urlpatterns = [
    path('admin/', admin.site.urls),
     path('',include('venueapp.urls'))
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
