from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    tools_used = models.CharField(max_length=200)
    deploy_link = models.URLField(blank=True)


class Skill(models.Model):
    skill_name = models.CharField(max_length=150)
    certificate = models.FileField(upload_to='certificates/', blank=True, null=True)


class Contact(models.Model):
    name = models.CharField(max_length=150)
    contact_no = models.CharField(max_length=20)
    mail_id = models.EmailField()
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class JobExperience(models.Model):
    role = models.CharField(max_length=200)
    company_name = models.CharField(max_length=200)
    company_location = models.CharField(max_length=200)

    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)

    company_photo = models.ImageField(upload_to='company/')
