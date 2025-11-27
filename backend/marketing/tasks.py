from django.utils.translation import gettext_lazy as _
from celery import shared_task
from django.core.mail import send_mail
from django.utils import timezone
from notifications.utils import send_push_notification
from .models import Campaign, CampaignLog


@shared_task
def send_campaign_task(campaign_id):
    try:
        campaign = Campaign.objects.get(id=campaign_id)
    except Campaign.DoesNotExist:
        return

    # Собираем пользователей из сегментов кампании
    target_users = set()
    for segment in campaign.segments.all():
        target_users.update(segment.generate_users())

    # Получаем шаблоны сообщений
    templates = campaign.messages.all()

    for user in target_users:
        for template in templates:
            log = CampaignLog.objects.create(
                campaign=campaign,
                user=user,
                message_type=template.message_type,
                status="pending",
            )

            try:
                if template.message_type == "email" and user.email:
                    send_mail(
                        subject=template.title,
                        message=template.body,
                        from_email=None,  # берется DEFAULT_FROM_EMAIL
                        recipient_list=[user.email],
                    )
                    log.status = "sent"

                elif template.message_type == "push":
                    send_push_notification(user, template.title, template.body)
                    log.status = "sent"

                # здесь можно добавить SMS, если интеграция будет готова
                else:
                    log.status = "failed"
                    log.error_message = "Unsupported or missing channel"

            except Exception as e:
                log.status = "failed"
                log.error_message = str(e)

            log.sent_at = timezone.now()
            log.save()
