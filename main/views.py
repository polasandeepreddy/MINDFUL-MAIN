from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import JsonResponse
from django.core.mail import send_mail
from django.conf import settings
from .models import *
from .forms import ContactForm, NewsletterForm

def home(request):
    """Home page with hero section and featured content"""
    featured_services = Service.objects.filter(is_featured=True)[:6]
    featured_projects = Project.objects.filter(is_featured=True)[:6]
    featured_testimonials = Testimonial.objects.filter(is_featured=True)[:5]
    featured_team = TeamMember.objects.filter(is_featured=True)[:6]
    recent_blog_posts = BlogPost.objects.filter(is_published=True)[:3]
    clients = Client.objects.filter(is_featured=True)
    
    # Company stats (you can make these dynamic)
    stats = {
        'projects_completed': Project.objects.count(),
        'happy_clients': Client.objects.count(),
        'team_members': TeamMember.objects.count(),
        'years_experience': 10,
    }
    
    context = {
        'featured_services': featured_services,
        'featured_projects': featured_projects,
        'featured_testimonials': featured_testimonials,
        'featured_team': featured_team,
        'recent_blog_posts': recent_blog_posts,
        'clients': clients,
        'stats': stats,
    }
    return render(request, 'main/home.html', context)

def services(request):
    """Services page with all services"""
    category = request.GET.get('category', 'all')
    
    if category == 'all':
        services_list = Service.objects.all()
    else:
        services_list = Service.objects.filter(category=category)
    
    categories = Service.CATEGORY_CHOICES
    
    context = {
        'services': services_list,
        'categories': categories,
        'current_category': category,
    }
    return render(request, 'main/services.html', context)

def service_detail(request, pk):
    """Individual service detail page"""
    service = get_object_or_404(Service, pk=pk)
    related_services = Service.objects.filter(category=service.category).exclude(pk=pk)[:3]
    
    context = {
        'service': service,
        'related_services': related_services,
    }
    return render(request, 'main/service_detail.html', context)

def industries(request):
    """Industries we serve"""
    industries_list = Industry.objects.all()
    
    context = {
        'industries': industries_list,
    }
    return render(request, 'main/industries.html', context)

def portfolio(request):
    """Portfolio/Our Work page"""
    category = request.GET.get('category', 'all')
    
    if category == 'all':
        projects_list = Project.objects.all()
    else:
        projects_list = Project.objects.filter(category=category)
    
    categories = Project.CATEGORY_CHOICES
    
    # Pagination
    paginator = Paginator(projects_list, 9)
    page_number = request.GET.get('page')
    projects = paginator.get_page(page_number)
    
    context = {
        'projects': projects,
        'categories': categories,
        'current_category': category,
    }
    return render(request, 'main/portfolio.html', context)

def project_detail(request, pk):
    """Individual project detail page"""
    project = get_object_or_404(Project, pk=pk)
    related_projects = Project.objects.filter(category=project.category).exclude(pk=pk)[:3]
    
    context = {
        'project': project,
        'related_projects': related_projects,
    }
    return render(request, 'main/project_detail.html', context)

def clients(request):
    """Our Clients page"""
    clients_list = Client.objects.all()
    featured_clients = Client.objects.filter(is_featured=True)
    
    context = {
        'clients': clients_list,
        'featured_clients': featured_clients,
    }
    return render(request, 'main/clients.html', context)

def about(request):
    """About Us page"""
    team_members = TeamMember.objects.all()
    company_info = CompanyInfo.objects.first()
    
    # Company stats
    stats = {
        'projects_completed': Project.objects.count(),
        'happy_clients': Client.objects.count(),
        'team_members': TeamMember.objects.count(),
        'years_experience': 10,
    }
    
    context = {
        'team_members': team_members,
        'company_info': company_info,
        'stats': stats,
    }
    return render(request, 'main/about.html', context)

def team(request):
    """Team page"""
    team_members = TeamMember.objects.all()
    
    context = {
        'team_members': team_members,
    }
    return render(request, 'main/team.html', context)

def careers(request):
    """Careers page with job vacancies"""
    job_vacancies = JobVacancy.objects.filter(is_active=True)
    
    context = {
        'job_vacancies': job_vacancies,
    }
    return render(request, 'main/careers.html', context)

def job_detail(request, pk):
    """Individual job detail page"""
    job = get_object_or_404(JobVacancy, pk=pk, is_active=True)
    
    context = {
        'job': job,
    }
    return render(request, 'main/job_detail.html', context)

def blog(request):
    """Blog page"""
    category = request.GET.get('category')
    search = request.GET.get('search')
    
    posts = BlogPost.objects.filter(is_published=True)
    
    if category:
        posts = posts.filter(category=category)
    
    if search:
        posts = posts.filter(
            Q(title__icontains=search) | 
            Q(content__icontains=search) |
            Q(excerpt__icontains=search)
        )
    
    # Get categories for filter
    categories = BlogPost.objects.filter(is_published=True).values_list('category', flat=True).distinct()
    
    # Pagination
    paginator = Paginator(posts, 6)
    page_number = request.GET.get('page')
    blog_posts = paginator.get_page(page_number)
    
    # Featured post
    featured_post = BlogPost.objects.filter(is_featured=True, is_published=True).first()
    
    context = {
        'blog_posts': blog_posts,
        'featured_post': featured_post,
        'categories': categories,
        'current_category': category,
        'search_query': search,
    }
    return render(request, 'main/blog.html', context)

def blog_detail(request, slug):
    """Individual blog post detail page"""
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)
    related_posts = BlogPost.objects.filter(
        category=post.category, 
        is_published=True
    ).exclude(slug=slug)[:3]
    
    context = {
        'post': post,
        'related_posts': related_posts,
    }
    return render(request, 'main/blog_detail.html', context)

def social_responsibility(request):
    """Social Responsibility page"""
    return render(request, 'main/social_responsibility.html')

def contact(request):
    """Contact page with form"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Save the message
            contact_message = form.save()
            
            # Send email notification (optional)
            try:
                send_mail(
                    subject=f"New Contact Message: {contact_message.subject}",
                    message=f"From: {contact_message.name} ({contact_message.email})\n\n{contact_message.message}",
                    from_email=settings.EMAIL_HOST_USER,
                    recipient_list=[settings.EMAIL_HOST_USER],
                    fail_silently=True,
                )
            except:
                pass
            
            messages.success(request, 'Thank you for your message! We will get back to you soon.')
            return redirect('contact')
    else:
        form = ContactForm()
    
    company_info = CompanyInfo.objects.first()
    
    context = {
        'form': form,
        'company_info': company_info,
    }
    return render(request, 'main/contact.html', context)

def newsletter_signup(request):
    """Newsletter signup via AJAX"""
    if request.method == 'POST':
        form = NewsletterForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            newsletter, created = Newsletter.objects.get_or_create(email=email)
            
            if created:
                return JsonResponse({'success': True, 'message': 'Successfully subscribed to newsletter!'})
            else:
                return JsonResponse({'success': False, 'message': 'Email already subscribed.'})
        else:
            return JsonResponse({'success': False, 'message': 'Please enter a valid email address.'})
    
    return JsonResponse({'success': False, 'message': 'Invalid request method.'})

#def web_development(request):
#   technologies = [
#      'React', 'Vue.js', 'Angular', 'Node.js', 'Python',
#     'Django', 'PHP', 'Next.js', 'MongoDB',
#    'PostgreSQL', 'Tailwind CSS', 'GraphQL'
#]
#return render(request, 'DevelopmentPages/web-development.html', {
#   'technologies': technologies,
#})-->

def web_development(request):
    why_choose_us = [
        'Expert Team',
        'Modern Technologies',
        'Scalable Solutions',
        '24/7 Support',
        'Agile Methodology',
        'Quality Assurance'
    ]
    return render(request, 'DevelopmentPages/web-development.html', {
        'why_choose_us': why_choose_us
    })
from django.shortcuts import render

# Service Detail (if using dynamic detail page)
def service_detail(request, pk):
    return render(request, 'DevelopmentPages/service_detail.html', {'pk': pk})


# Web Development
def web_development(request):
    category = request.GET.get('category')
    return render(request, 'DevelopmentPages/web-development.html', {'category': category})


# Mobile Development
def mobile_development(request):
    category = request.GET.get('category')
    return render(request, 'DevelopmentPages/mobile-development.html', {'category': category})


# Data Science
def data_science(request):
    category = request.GET.get('category')
    return render(request, 'DevelopmentPages/data-science.html', {'category': category})


# UI/UX Design
def ui_ux_design(request):
    category = request.GET.get('category')
    return render(request, 'DevelopmentPages/ui-ux-design.html', {'category': category})


# Cloud Development
def cloud_development(request):
    category = request.GET.get('category')
    return render(request, 'DevelopmentPages/cloud-development.html', {'category': category})


# DevOps
def devops(request):
    category = request.GET.get('category')
    return render(request, 'DevelopmentPages/devops.html', {'category': category})


# Cyber Security
def cyber_security(request):
    category = request.GET.get('category')
    return render(request, 'DevelopmentPages/cyber-security.html', {'category': category})


# Enterprise Software Development
def enterprise_software_development(request):
    category = request.GET.get('category')
    return render(request, 'DevelopmentPages/enterprise-software-development.html', {'category': category})


# N8N Development
def n8n_development(request):
    category = request.GET.get('category')
    return render(request, 'DevelopmentPages/n8n-development.html', {'category': category})


# EDI Integration
def edi_integration(request):
    category = request.GET.get('category')
    return render(request, 'DevelopmentPages/edi-integration.html', {'category': category})
