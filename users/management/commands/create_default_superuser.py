from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

class Command(BaseCommand):
    help = 'Create a default superuser if not exists'

    def handle(self, *args, **options):
        User = get_user_model()
        email = 'admin@example.com'
        password = 'adminpass123'
        if User.objects.filter(email=email).exists():
            self.stdout.write(self.style.WARNING(f'Superuser with email {email} already exists.'))
        else:
            try:
                User.objects.create_superuser(email=email, password=password)
            except TypeError:
                # Fallback for custom user managers that expect username
                user = User(email=email, is_staff=True, is_superuser=True)
                user.set_password(password)
                user.save()
            self.stdout.write(self.style.SUCCESS(f'Created superuser: {email}'))
