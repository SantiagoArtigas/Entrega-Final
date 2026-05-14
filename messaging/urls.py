from django.urls import path
from . import views

app_name = 'messaging'

urlpatterns = [
    path('', views.inbox, name='inbox'),
    path('enviados/', views.sent_messages, name='sent'),
    path('<int:pk>/', views.message_detail, name='detail'),
    path('nuevo/', views.send_message, name='send'),
    path('nuevo/<str:username>/', views.send_message, name='send_to'),
    path('<int:pk>/eliminar/', views.delete_message, name='delete'),
]
