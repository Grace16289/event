from django.urls import path
from event import views

urlpatterns=[
    path('',views.index,name="index"),
    path('upload/',views.UploadVideo,name="UploadVideo"),
    path('displayvideo/',views.displayVideo,name="displayvideo"),
    path('search_view/',views.search_view,name="search_view"),
    path('user_login/',views.user_login,name="user_login"),
    path('register/',views.register,name="register"),
    path('restricted/',views.restricted,name="restricted"),
    path('user_logout/',views.user_logout,name="user_logout"),
    
    ]
