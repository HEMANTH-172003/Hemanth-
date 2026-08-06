import json
import os
import urllib.request
from django.core.management.base import BaseCommand, CommandError
from base.models import Project, Skill, JobExperience


class Command(BaseCommand):
    help = "Imports or synchronizes external portfolio data (Projects, Skills, JobExperience) from a JSON file or URL."

    def add_arguments(self, parser):
        parser.add_argument(
            '--file',
            '-f',
            type=str,
            default='data/portfolio_data.json',
            help='Path to external JSON file containing portfolio models data.'
        )
        parser.add_argument(
            '--url',
            '-u',
            type=str,
            help='Remote HTTP/HTTPS URL returning JSON payload of portfolio models data.'
        )
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing model data before importing new records.'
        )

    def handle(self, *args, **options):
        file_path = options['file']
        remote_url = options['url']
        clear_data = options['clear']

        # 1. Fetch JSON Payload
        data = None
        if remote_url:
            self.stdout.write(f"Fetching remote portfolio data from {remote_url}...")
            try:
                req = urllib.request.Request(remote_url, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req) as response:
                    data = json.loads(response.read().decode('utf-8'))
            except Exception as e:
                raise CommandError(f"Failed to fetch data from URL {remote_url}: {e}")
        else:
            if not os.path.isabs(file_path):
                file_path = os.path.join(os.getcwd(), file_path)

            if not os.path.exists(file_path):
                self.stdout.write(self.style.WARNING(f"File '{file_path}' not found. Skipping data import."))
                return

            self.stdout.write(f"Reading portfolio data from file: {file_path}")
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
            except Exception as e:
                raise CommandError(f"Failed to parse JSON file '{file_path}': {e}")

        if not isinstance(data, dict):
            raise CommandError("Invalid JSON structure. Root element must be a JSON object.")

        # 2. Optionally Clear Existing Data
        if clear_data:
            self.stdout.write(self.style.WARNING("Clearing existing Project, Skill, and JobExperience records..."))
            Project.objects.all().delete()
            Skill.objects.all().delete()
            JobExperience.objects.all().delete()

        # 3. Import Projects
        projects_list = data.get('projects', [])
        imported_projects = 0
        for p in projects_list:
            title = p.get('title')
            if not title:
                continue
            Project.objects.update_or_create(
                title=title,
                defaults={
                    'description': p.get('description', ''),
                    'tools_used': p.get('tools_used', ''),
                    'deploy_link': p.get('deploy_link', '')
                }
            )
            imported_projects += 1
        self.stdout.write(self.style.SUCCESS(f"Successfully processed {imported_projects} Project(s)."))

        # 4. Import Skills
        skills_list = data.get('skills', [])
        imported_skills = 0
        for s in skills_list:
            skill_name = s.get('skill_name')
            if not skill_name:
                continue
            Skill.objects.update_or_create(
                skill_name=skill_name,
                defaults={
                    # Keep existing certificate file if present, otherwise set path if provided
                }
            )
            imported_skills += 1
        self.stdout.write(self.style.SUCCESS(f"Successfully processed {imported_skills} Skill(s)."))

        # 5. Import Job Experiences
        exp_list = data.get('experiences', [])
        imported_exp = 0
        for e in exp_list:
            role = e.get('role')
            company_name = e.get('company_name')
            if not role or not company_name:
                continue
            
            start_date = e.get('start_date')
            end_date = e.get('end_date') if e.get('end_date') else None
            company_location = e.get('company_location', '')
            company_photo = e.get('company_photo', '')

            JobExperience.objects.update_or_create(
                role=role,
                company_name=company_name,
                defaults={
                    'company_location': company_location,
                    'start_date': start_date,
                    'end_date': end_date,
                    'company_photo': company_photo
                }
            )
            imported_exp += 1
        self.stdout.write(self.style.SUCCESS(f"Successfully processed {imported_exp} Experience record(s)."))

        self.stdout.write(self.style.SUCCESS("All external portfolio model data successfully synchronized!"))
