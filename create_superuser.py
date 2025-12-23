from django.contrib.auth import get_user_model

User = get_user_model()

email = "admin@example.com"
password = "adminpass123"

if User.objects.filter(email=email).exists():
    print(f"Superuser with email {email} already exists.")
else:
    User.objects.create_superuser(email=email, password=password)
    print(f"Created superuser: {email}")
