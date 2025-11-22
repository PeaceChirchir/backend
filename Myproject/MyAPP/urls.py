from django.urls import path
from . import views
from .views import*

urlpatterns = [
    path('',views.Home,name="home"),
    path('create/',views.StdForm,name='std'),
    path('registStudent/',views.registStudent,name='regist_student'),
    path('fetch-std',views.retrieveStd,name='fetch-std'),
    path('updatestd/<int:pk>',views.updatestd,name='updatestd'),
    path('deletestd/<int:pk>',views.deletestd,name='deletestd'),
    path('signup/',views.UserRegistration,name='signup'),
    path('login/',views.login_view,name='signin'),
    path('logout/',views.logout_view,name='signout'),
    path('media/',views.CreatePerson,name='media'),

]
