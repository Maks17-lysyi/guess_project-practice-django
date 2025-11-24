from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('guessgame_app.urls')),  # корінь веде на наш застосунок
]
