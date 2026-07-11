from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

from projects.models import Category, Tag

User = get_user_model()


class Command(BaseCommand):
    help = 'Seed admin account, categories, and sample data'

    def handle(self, *args, **options):
        if not User.objects.filter(email='admin@nilotictrust.com').exists():
            User.objects.create_superuser(
                email='admin@nilotictrust.com',
                password='admin123456',
                first_name='Admin',
                last_name='User',
            )
            self.stdout.write(self.style.SUCCESS('Created admin account (admin@nilotictrust.com / admin123456)'))
        else:
            self.stdout.write('Admin account already exists')

        categories = [
            ('Agriculture', 'agriculture'),
            ('Technology', 'technology'),
            ('Education', 'education'),
            ('Health', 'health'),
            ('Environment', 'environment'),
            ('Heritage', 'heritage'),
            ('Community', 'community'),
        ]
        for name, slug in categories:
            Category.objects.get_or_create(name=name, slug=slug)

        self.stdout.write(self.style.SUCCESS(f'Seeded {Category.objects.count()} categories'))
