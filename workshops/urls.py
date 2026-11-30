from django.urls import path
from . import views
app_name='workshops'
urlpatterns=[path('',views.catalog,name='catalog'),path('<int:pk>/',views.detail,name='detail'),path('manage/board/',views.manage,name='manage'),path('manage/create/',views.workshop_create,name='create'),path('manage/<int:pk>/edit/',views.workshop_update,name='update'),path('manage/<int:pk>/delete/',views.workshop_delete,name='delete'),path('proposal/new/',views.proposal_create,name='proposal'),path('proposal/<int:pk>/review/',views.proposal_review,name='review')]
