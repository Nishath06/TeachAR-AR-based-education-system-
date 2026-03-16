from django.contrib import admin
from django.urls import path, include

import mainapp.urls
import userauth.urls

urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/', include(userauth.urls)),
    path('', include(mainapp.urls)),

]

from django.conf import settings
from django.conf.urls.static import static
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)