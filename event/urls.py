from django.urls import path
from .import views





urlpatterns = [
    

    path('', views.index, name='index'),
    path('about/', views.about, name='about'),

    path('student_registration/', views.student_registration, name='student_registration'),
    


    path('Login/', views.Login, name='Login'),
    path('Logout/', views.Logout, name='Logout'),

   
    path('student_dashboard/', views.student_dashboard, name='student_dashboard'),
    path('my_account/', views.my_account, name='my_account'),
    path('ongoing-events/', views.ongoing_events, name='ongoing_events'),
    path('upcoming_events/', views.upcoming_events, name='upcoming_events'),
    path('register_event/<int:event_id>/', views.register_event, name='register_event'),
    path('register_event_success/', views.register_event_success, name='register_event_success'),
    path('published_results/', views.published_results, name='published_results'),         

    
    path('faculty_dashboard/', views.faculty_dashboard, name='faculty_dashboard'),
    path('user-list/', views.user_list, name='user_list'),
    path('add_event/', views.add_event, name='add_event'),
    path('add_event_success/', views.add_event_success, name='add_event_success'),
    path('edit_event/<int:event_id>/', views.edit_event, name='edit_event'),
    path('update_success/', views.update_success, name='update_success'),
    path('delete_success/', views.delete_success, name='delete_success'),
    path('event_participants/', views.event_participants, name='event_participants'),
    path('result-entry/', views.result_entry, name='result_entry'),
    path('submit_successful/', views.submit_successful, name='submit_successful'),
    path('event_results/', views.event_results, name='event_results'), 
    path('event_list/', views.event_list, name='event_list'), 
   
 
               

            

        
    

]