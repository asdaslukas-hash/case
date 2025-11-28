from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()


class Command(BaseCommand):
    help = "Create a development superuser (admin/admin)"

    def handle(self, *args, **options):
        if User.objects.filter(username="admin").exists():
            self.stdout.write(self.style.WARNING("Superuser 'admin' already exists"))
            return

        User.objects.create_superuser(username="admin", email="admin@localhost", password="admin")
        self.stdout.write(self.style.SUCCESS("Created superuser: admin/admin"))

