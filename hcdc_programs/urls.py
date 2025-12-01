from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('main.urls')),        # Main app handles group pages
    path('account/', include(('account.urls', 'account'),
         namespace='account')),  # add namespace
]
