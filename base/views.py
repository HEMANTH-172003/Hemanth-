from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from .models import *

# Create your views here.
def home(request):
    jobs = JobExperience.objects.all()
    featured_projects = Project.objects.all()[:3]
    featured_skills = Skill.objects.all()[:6]
    return render(request, 'home.html', {
        'jobs': jobs,
        'featured_projects': featured_projects,
        'featured_skills': featured_skills
    })


def about(request):
    return render(request,'about.html')

def projects(request):
    projects_data = Project.objects.all()
    return render(request, 'projects.html', {'projects': projects_data})

def skills(request):
    skills_data = Skill.objects.all()
    return render(request, 'skills.html', {'skills': skills_data})

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        contact_no = request.POST.get('contact_no')
        mail_id = request.POST.get('mail_id')
        msg = request.POST.get('message')

        # 1. Save to Database
        Contact.objects.create(
            name=name,
            contact_no=contact_no,
            mail_id=mail_id,
            message=msg
        )

        # 2. Send Email Notification
        subject = f"Portfolio Inquiry from {name}"
        email_body = f"""You have received a new message on your Portfolio!

Name: {name}
Email: {mail_id}
Phone: {contact_no}

Message:
{msg}

---
Sent automatically from Hemanth's Portfolio.
"""
        try:
            send_mail(
                subject=subject,
                message=email_body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.RECIPIENT_EMAIL],
                fail_silently=False,
            )
        except Exception as e:
            print("Email sending notice:", e)

        return render(request, 'contact.html', {'success': True})

    return render(request,'contact.html')