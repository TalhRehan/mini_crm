from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from leads.models import Lead, Note
import random


SOURCES = ['Facebook Ads', 'Google Ads', 'Referral', 'Website', 'Cold Email', 'LinkedIn']
STATUSES = ['new', 'contacted', 'qualified', 'closed', 'lost']

SAMPLE_LEADS = [
    ('Ahmed Raza', 'ahmed.raza@email.com', '0300-1234567'),
    ('Sara Khan', 'sara.khan@email.com', '0321-9876543'),
    ('John Mitchell', 'john.m@company.com', '0333-1112222'),
    ('Fatima Malik', 'fatima@bizmail.com', '0312-4445566'),
    ('David Lee', 'david.lee@corp.com', '0345-7778899'),
    ('Ayesha Siddiqui', 'ayesha.s@outlook.com', '0311-2223344'),
    ('Carlos Diaz', 'carlos.d@gmail.com', '0322-6667788'),
    ('Zara Hussain', 'zara.h@webmail.com', '0301-3334455'),
    ('Michael Brown', 'mbrown@enterprise.com', '0344-8889900'),
    ('Nadia Iqbal', 'nadia.i@mail.com', '0313-5556677'),
    ('Oliver Smith', 'oliver.s@biz.com', '0323-1234321'),
    ('Hina Baig', 'hina.b@agency.com', '0302-9876789'),
]

SAMPLE_NOTES = [
    'Called the client, left a voicemail.',
    'Sent introductory email with service details.',
    'Client requested a quotation — sent via email.',
    'Follow-up scheduled for next week.',
    'Client seems interested, waiting for budget approval.',
    'Meeting confirmed for Thursday 3pm.',
    'No response after two attempts.',
    'Sent proposal document.',
]


class Command(BaseCommand):
    help = 'Seed database with sample leads and notes'

    def handle(self, *args, **kwargs):
        user = User.objects.filter(is_superuser=True).first()
        if not user:
            self.stdout.write(self.style.ERROR('Create a superuser first.'))
            return

        if Lead.objects.exists():
            self.stdout.write('Leads already exist — skipping seed.')
            return

        for full_name, email, phone in SAMPLE_LEADS:
            lead = Lead.objects.create(
                full_name=full_name,
                email=email,
                phone=phone,
                source=random.choice(SOURCES),
                status=random.choice(STATUSES),
                remarks='Auto-generated seed record.',
                assigned_to=user,
            )
            # Add 1-2 notes per lead
            for _ in range(random.randint(1, 2)):
                Note.objects.create(
                    lead=lead,
                    author=user,
                    body=random.choice(SAMPLE_NOTES),
                )

        self.stdout.write(self.style.SUCCESS(f'Seeded {len(SAMPLE_LEADS)} leads successfully.'))