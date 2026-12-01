from django.contrib import admin
from .models import (
    BookingRequest,
    ContentBlock,
    ContactMessage,
    FAQ,
    Project,
    ProjectImage,
    Service,
    SiteSettings,
    ChatInteractionLog,
)

class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'sort_order', 'is_published', 'created_at')
    list_filter = ('is_published',)
    search_fields = ('title', 'subtitle', 'description', 'problem', 'solution', 'impact')
    inlines = [ProjectImageInline]

@admin.register(ChatInteractionLog)
class ChatInteractionLogAdmin(admin.ModelAdmin):
    list_display = ('language', 'short_question', 'approved_for_training', 'latency_ms', 'created_at')
    list_filter = ('approved_for_training', 'language', 'model_name')
    search_fields = ('user_message', 'assistant_reply', 'corrected_reply')

    def short_question(self, obj):
        return obj.user_message[:60]

admin.site.register([ContactMessage, FAQ, Service, SiteSettings, BookingRequest, ContentBlock, ProjectImage])
