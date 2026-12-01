from django.db import models

class Project(models.Model):
    title = models.CharField(max_length=255, null=True, blank=True)
    subtitle = models.CharField(max_length=255, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    problem = models.TextField(null=True, blank=True)
    solution = models.TextField(null=True, blank=True)
    impact = models.TextField(null=True, blank=True)
    tags = models.JSONField(default=list, null=True, blank=True)
    metric_value = models.CharField(max_length=100, null=True, blank=True)
    metric_label = models.CharField(max_length=100, null=True, blank=True)
    mockup_1 = models.ImageField(upload_to='projects/', null=True, blank=True)
    mockup_2 = models.ImageField(upload_to='projects/', null=True, blank=True)
    mockup_3 = models.ImageField(upload_to='projects/', null=True, blank=True)
    mockup_4 = models.ImageField(upload_to='projects/', null=True, blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title or f"Project {self.id}"


class ProjectImage(models.Model):
    project = models.ForeignKey(Project, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='projects/')
    caption = models.CharField(max_length=255, blank=True, default='')
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f"Image for {self.project.title or self.project.id} ({self.id})"


class ContactMessage(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    message = models.TextField()
    service_needed = models.CharField(max_length=120, blank=True, default='')
    budget_range = models.CharField(max_length=120, blank=True, default='')
    timeline = models.CharField(max_length=120, blank=True, default='')
    target_date = models.CharField(max_length=50, blank=True, default='')
    deadline_context = models.CharField(max_length=255, blank=True, default='')
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} ({self.email})"


class Service(models.Model):
    slug = models.SlugField(max_length=120, unique=True)
    title = models.CharField(max_length=255)
    short_title = models.CharField(max_length=120, blank=True, default='')
    client_need = models.CharField(max_length=500, blank=True, default='')
    one_liner = models.TextField(blank=True, default='')
    explore_label = models.CharField(max_length=150, blank=True, default='')
    hero_intro = models.TextField(blank=True, default='')
    what_we_build = models.JSONField(default=list, blank=True)
    possible_scope = models.JSONField(default=list, blank=True)
    first_release_heading = models.CharField(max_length=255, blank=True, default='')
    first_release_body = models.TextField(blank=True, default='')
    deliverables = models.JSONField(default=list, blank=True)
    process_steps = models.JSONField(default=list, blank=True)
    faqs = models.JSONField(default=list, blank=True)
    cta_label = models.CharField(max_length=150, blank=True, default='')
    contact_option = models.CharField(max_length=120, blank=True, default='')
    has_automation_demo = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['sort_order', 'id']

    def __str__(self):
        return self.title


class FAQ(models.Model):
    question = models.CharField(max_length=500)
    answer = models.TextField()
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.question


class SiteSettings(models.Model):
    facebook_url = models.URLField(max_length=500, null=True, blank=True, default="https://facebook.com")
    whatsapp_number = models.CharField(max_length=50, null=True, blank=True, default="1234567890")
    phone_number = models.CharField(max_length=50, null=True, blank=True, default="+1234567890")
    email_address = models.EmailField(null=True, blank=True, default="contact@innovativeark.com")
    office_address = models.CharField(max_length=500, null=True, blank=True)
    map_url = models.URLField(max_length=1000, null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.pk = 1
        super(SiteSettings, self).save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self):
        return "Site Settings"


class BookingRequest(models.Model):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    name = models.CharField(max_length=255)
    email = models.EmailField()
    project_type = models.CharField(max_length=255)
    preferred_date = models.DateField()
    preferred_time = models.CharField(max_length=50)
    timezone = models.CharField(max_length=100, default='Asia/Dhaka')
    brief = models.TextField(blank=True, default='')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    internal_note = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.preferred_date} {self.preferred_time}"


class ContentBlock(models.Model):
    key = models.SlugField(max_length=120, unique=True)
    label = models.CharField(max_length=255)
    value = models.JSONField(default=dict, blank=True)
    is_published = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['key']

    def __str__(self):
        return self.label


class AdminNotification(models.Model):
    NOTIFICATION_TYPES = [
        ('booking', 'Booking Request'),
        ('contact', 'Contact Message'),
        ('system', 'System Alert'),
    ]
    title = models.CharField(max_length=255)
    body = models.TextField()
    category = models.CharField(max_length=50, choices=NOTIFICATION_TYPES, default='booking')
    reference_id = models.IntegerField(null=True, blank=True)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} ({self.created_at.strftime('%Y-%m-%d %H:%M')})"


class DeviceToken(models.Model):
    token = models.CharField(max_length=500, unique=True)
    device_type = models.CharField(max_length=50, default='android')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.device_type} - {self.token[:20]}..."


class ChatInteractionLog(models.Model):
    session_id = models.CharField(max_length=120, blank=True, default='')
    language = models.CharField(max_length=16, default='en')
    user_message = models.TextField()
    assistant_reply = models.TextField()
    corrected_reply = models.TextField(blank=True, default='')
    model_name = models.CharField(max_length=80, default='ark-ai')
    latency_ms = models.PositiveIntegerField(default=0)
    approved_for_training = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"[{self.language}] {self.user_message[:50]}"

