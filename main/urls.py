from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),
    
    # Services
    path('services/', views.services, name='services'),
    path('services/<int:pk>/', views.service_detail, name='service_detail'),
    path('web-development/', views.web_development, name='web_development'),
    path('mobile-development/', views.mobile_development, name='mobile_development'),
    path('data-science/', views.data_science, name='Data_science'),
    path('data-science/', views.data_science, name='Data_science'),
    path('ui-ux-design/', views.ui_ux_design, name='ui_ux_design'),
    path('cloud-development/', views.cloud_development, name='cloud_development'),
    path('devops/', views.devops, name='devops'),
    path('cyber-security/', views.cyber_security, name='cyber_security'),
    path('enterprise-software-development/', views.enterprise_software_development, name='enterprise_software_development'),
    path('n8n-development/', views.n8n_development, name='n8n_development'),
    path('edi-integration/', views.edi_integration, name='edi_integration'),

    

    
    # Industries
    path('industries/', views.industries, name='industries'),
    
    # Portfolio/Our Work
    path('portfolio/', views.portfolio, name='portfolio'),
    path('portfolio/<int:pk>/', views.project_detail, name='project_detail'),
    
    # Clients
    path('clients/', views.clients, name='clients'),
    
    # About & Team
    path('about/', views.about, name='about'),
    path('team/', views.team, name='team'),
    
    # Careers
    path('careers/', views.careers, name='careers'),
    path('careers/<int:pk>/', views.job_detail, name='job_detail'),
    
    # Blog
    path('blog/', views.blog, name='blog'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),
    
    # Social Responsibility
    path('social-responsibility/', views.social_responsibility, name='social_responsibility'),
    
    # Contact
    path('contact/', views.contact, name='contact'),
    
    # AJAX endpoints
    path('newsletter-signup/', views.newsletter_signup, name='newsletter_signup'),
]
