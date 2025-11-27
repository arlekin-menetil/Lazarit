from django.utils.translation import gettext_lazy as _
from django.contrib import admin
from marketing.models import Campaign, Segment, MessageTemplate, CampaignLog, PromoCode


@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ('name', 'active', 'start_at', 'end_at')
    list_filter = ('active',)
    search_fields = ('name',)
    filter_horizontal = ('segments',)  # ✅ работает, так как в Campaign есть ManyToMany к Segment


@admin.register(Segment)
class SegmentAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    filter_horizontal = ('users',)


@admin.register(MessageTemplate)
class MessageTemplateAdmin(admin.ModelAdmin):
    list_display = ('campaign', 'title', 'message_type', 'created_at')
    list_filter = ('message_type',)
    search_fields = ('title', 'body')


@admin.register(CampaignLog)
class CampaignLogAdmin(admin.ModelAdmin):
    list_display = ('campaign', 'user', 'message_type', 'status', 'sent_at')
    list_filter = ('message_type', 'status')
    search_fields = ('user__username', 'campaign__name')


@admin.register(PromoCode)
class PromoCodeAdmin(admin.ModelAdmin):
    list_display = ('code', 'discount_percent', 'discount_amount', 'valid_from', 'valid_until', 'usage_limit', 'used_count', 'campaign')
    list_filter = ('valid_from', 'valid_until', 'campaign')
    search_fields = ('code',)
