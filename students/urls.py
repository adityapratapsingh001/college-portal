from django.urls import path,re_path
from . import views
urlpatterns = [
    path('',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),
    path('courses/',views.courses,name='courses'),
    path('student_search/',views.student_search,name='student_search'),
    path('student_register/',views.student_register,name='student_register'),
    path('student/<int:student_id>/',views.student_details,name='student_details')
    # re_path(r'student-regex/()')
    
]