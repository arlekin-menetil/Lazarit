from django.utils.translation import gettext_lazy as _
from django.core.management.base import BaseCommand, CommandError
from marketing.models import Campaign
from marketing.tasks import send_campaign_task

class Command(BaseCommand):
    help = "Run campaign by id (schedules a celery task)"

    def add_arguments(self, parser):
        parser.add_argument('campaign_id', type=int)

    def handle(self, *args, **options):
        cid = options['campaign_id']
        try:
            c = Campaign.objects.get(pk=cid)
        except Campaign.DoesNotExist:
            raise CommandError("Campaign not found")
        send_campaign_task.delay(cid)
        self.stdout.write(self.style.SUCCESS(f"Campaign {cid} scheduled (celery)."))
