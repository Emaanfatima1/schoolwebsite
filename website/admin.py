from django.contrib import admin
from .models import Admission, News, Achievement, Gallery, Teacher, Event, ContactMessage, StudentProfile


@admin.register(Admission)
class AdmissionAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone', 'course', 'gender', 'created_at')
    list_filter = ('course', 'gender')
    search_fields = ('full_name', 'email')
    ordering = ('-created_at',)


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    ordering = ('-created_at',)


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ('title',)


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ('title',)


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'designation', 'department', 'email')
    list_filter = ('department',)
    search_fields = ('name', 'email')


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'location')
    ordering = ('date',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'is_read', 'created_at')
    list_filter = ('is_read',)
    search_fields = ('name', 'email', 'subject')
    ordering = ('-created_at',)


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'grade', 'roll_number', 'phone')
    search_fields = ('user__username', 'roll_number')