from django.contrib import admin
from django import forms

from .models import (
    BlogCategory,
    BlogComment,
    BlogPost,
    ContactMessage,
    NewsletterSubscriber,
    Project,
    ProjectBookmark,
    ProjectCategory,
    ProjectImage,
    Resume,
    Service,
    Skill,
    SkillCategory,
    Tag,
    Testimonial,
    VisitorEvent,
)


class BlogPostAdminForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = "__all__"
        widgets = {"content": forms.Textarea(attrs={"class": "rich-editor", "rows": 18})}


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "is_featured", "views", "created_at")
    list_filter = ("category", "is_featured")
    search_fields = ("title", "summary", "technologies")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [ProjectImageInline]


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    form = BlogPostAdminForm
    list_display = ("title", "category", "is_featured", "is_published", "views", "created_at")
    list_filter = ("category", "tags", "is_featured", "is_published")
    search_fields = ("title", "excerpt", "content")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("tags",)

    class BlogPostAdminForm(forms.ModelForm):
        class Meta:
            model = BlogPost
            fields = "__all__"
            widgets = {
                "content": forms.Textarea(attrs={"rows": 20})
            }


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("ip_address", "created_at", "updated_at")


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "company", "rating", "is_featured")
    list_filter = ("rating", "is_featured")
    search_fields = ("name", "company", "review")


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "order")
    prepopulated_fields = {"slug": ("title",)}


admin.site.register(SkillCategory)
admin.site.register(Skill)
admin.site.register(ProjectCategory)
admin.site.register(BlogCategory)
admin.site.register(Tag)
admin.site.register(BlogComment)
admin.site.register(Resume)
admin.site.register(NewsletterSubscriber)
admin.site.register(VisitorEvent)
admin.site.register(ProjectBookmark)
