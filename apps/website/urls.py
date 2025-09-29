from django.urls import path

from . import views

app_name = 'website'

urlpatterns = [
    path('', views.home, name='home'),
    path('services/', views.services_list, name='services'),
    path('portfolio/', views.portfolio_list, name='portfolio'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('blog/', views.blog_list, name='blog_list'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),
    path('privacy/', views.privacy_policy, name='privacy'),
    path('chat/send/', views.send_chat_message, name='chat_send'),
    path('chat/messages/', views.fetch_chat_messages, name='chat_messages'),
    path('panel/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('panel/chat/<str:session_key>/send/', views.admin_send_chat_message, name='admin_chat_send'),
    path('panel/chat/<str:session_key>/messages/', views.admin_fetch_chat_messages, name='admin_chat_messages'),
]
