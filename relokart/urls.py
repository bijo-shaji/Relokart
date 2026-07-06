# from django.contrib import admin
# from django.urls import path, include
# from django.conf.urls.static import static
# from django.conf import settings

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('dash/', include('adminpanel.urls', namespace='adminpanel')),
#     path('user/', include('userconfig.urls', namespace='userconfig')),
# ]

# urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('dash/', include('adminpanel.urls', namespace='adminpanel')),
    path('user/', include('userconfig.urls', namespace='userconfig')),
    
    # FIX: Set the root URL (http://127.0.0.1:8000/) to use userconfig urls
    path('', include('userconfig.urls', namespace='userconfig')),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)