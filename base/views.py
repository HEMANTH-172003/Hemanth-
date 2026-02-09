from django.shortcuts import render
from .models import *

# Create your views here.
def home(request):
    jobs = JobExperience.objects.all()
    return render(request, 'home.html', {'jobs': jobs})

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
        name = request.POST['name']
        contact_no = request.POST['contact_no']
        mail_id = request.POST['mail_id']
        msg =  request.POST['message']

        Contact.objects.create(
            name=name,
            contact_no=contact_no,
            mail_id=mail_id,
            message = msg
        )

        return render(request, 'contact.html', {'success': True})

    return render(request,'contact.html')