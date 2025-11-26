from django.urls import path
from . import views

app_name='schedule'

urlpatterns=[

    path('',views.IndexView.as_view(),name='index'),

    path('add/',views.CreateEventView.as_view(),name='add'),

    path('add/done/',views.AddSuccessView.as_view(),name='add_done'),

    path('schedule-detail/<int:pk>/',views.EventDetailView.as_view(),name='schedule_detail'),
     
    path('mypage/',views.MypageView.as_view(),name='mypage'),

    path('schedule/<int:pk>/delete/',views.ScheduleDeleteView.as_view(),name='schedule_delete'),

    path('schedule/<int:pk>/edit',views.EventUpdateView.as_view(),name='schedule_edit'),

    path('question/',views.QuestionView.as_view(),name='question'),
]