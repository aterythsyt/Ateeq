from django.db import models
from django.utils import timezone
from django.utils.text import slugify


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Service(TimeStampedModel):
    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, max_length=160, blank=True)
    short_description = models.CharField(max_length=255)
    description = models.TextField()
    icon = models.CharField(
        max_length=100,
        help_text="CSS class or icon identifier for this service (e.g. 'bi bi-camera').",
    )
    is_active = models.BooleanField(default=True)
    call_to_action = models.CharField(max_length=100, default='Book a discovery call')

    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class PortfolioProject(TimeStampedModel):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, max_length=220, blank=True)
    client_name = models.CharField(max_length=150, blank=True)
    description = models.TextField()
    featured_highlight = models.CharField(max_length=255, blank=True)
    service = models.ForeignKey(
        Service,
        related_name='projects',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    project_url = models.URLField(blank=True)
    image_url = models.URLField(blank=True)
    delivered_on = models.DateField(default=timezone.now)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ['-delivered_on']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class TeamMember(TimeStampedModel):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=150)
    bio = models.TextField(blank=True)
    photo_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} — {self.role}"


class BlogPost(TimeStampedModel):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, max_length=220, blank=True)
    excerpt = models.CharField(max_length=300)
    content = models.TextField()
    hero_image_url = models.URLField(blank=True)
    published_at = models.DateTimeField(default=timezone.now)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ['-published_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        if not self.published_at:
            self.published_at = timezone.now()
        super().save(*args, **kwargs)


class Inquiry(TimeStampedModel):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    company = models.CharField(max_length=150, blank=True)
    phone = models.CharField(max_length=30, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    is_resolved = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.subject} ({self.email})"


class ChatMessage(TimeStampedModel):
    session_key = models.CharField(max_length=40, db_index=True)
    name = models.CharField(max_length=120, blank=True)
    email = models.EmailField(blank=True)
    message = models.TextField()
    is_admin = models.BooleanField(default=False)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        author = 'Admin' if self.is_admin else (self.name or 'Visitor')
        return f"{author}: {self.message[:50]}"
