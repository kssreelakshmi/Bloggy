from django.db import models
from django.conf import settings
from django.utils import slugify
from django.utils import timezone

# Create your models here.

class BlogStatus(models.TextChoices):
    DRAFT = "draft", "Draft"
    PUBLISHED = "published", "Published"
    ARCHIVED = "archived", "Archived"


class Hashtag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"#{self.name}"


class Blog(models.Model):
    
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="blogs")
    title = models.CharField(max_length=255)
    cover_image = models.ImageField(
        upload_to="blogs/covers/",
        null=True,
        blank=True,
    )
    hashtags = models.ManyToManyField(Hashtag,blank=True,related_name="blogs")
    slug = models.SlugField(max_length=255, unique=True, blank=True)
    content = models.TextField()
    status = models.CharField(max_length=10, choices=BlogStatus.choices, default=BlogStatus.DRAFT)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(null=True, blank=True)
    archived_at = models.DateTimeField(null=True, blank=True)

    def save(self,*args, **kwargs):

        if self.status == BlogStatus.PUBLISHED:
            if not self.slug:
                base_slug = slugify(self.title)
                slug = base_slug
                count =  1
                while Blog.objects.filter(slug=slug).exists():
                    slug = f"{base_slug}-{count}"
                    count += 1
                self.slug = slug
            if not self.published_at:
                self.published_at = timezone.now()     
        if self.status == BlogStatus.ARCHIVED and not self.archived_at:
            self.archived_at = timezone.now()

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title        
