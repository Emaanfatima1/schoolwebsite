from django.db import models
from django.contrib.auth.models import User


class Admission(models.Model):
    GENDER_CHOICES = [('Male','Male'),('Female','Female'),('Other','Other')]
    COURSE_CHOICES = [('Grade 6','Grade 6'),('Grade 7','Grade 7'),('Grade 8','Grade 8'),('Grade 9','Grade 9'),('Grade 10','Grade 10')]
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default='Male')
    course = models.CharField(max_length=20, choices=COURSE_CHOICES, default='Grade 6')
    date_of_birth = models.DateField(null=True, blank=True)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['-created_at']
    def __str__(self):
        return self.full_name


class News(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'News'
    def __str__(self):
        return self.title


class Achievement(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, default='')
    def __str__(self):
        return self.title


class Gallery(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='gallery/')
    class Meta:
        verbose_name_plural = 'Gallery'
    def __str__(self):
        return self.title


class Teacher(models.Model):
    DEPARTMENT_CHOICES = [
        ('Science','Science'),('Mathematics','Mathematics'),('English','English'),
        ('Social Studies','Social Studies'),('Arts','Arts'),
        ('Physical Education','Physical Education'),('Administration','Administration'),
    ]
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES, default='Science')
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='teachers/', blank=True, null=True)
    email = models.EmailField(blank=True)
    joined = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.name


class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    location = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='events/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['date']
    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    class Meta:
        ordering = ['-created_at']
    def __str__(self):
        return f"{self.name} — {self.subject}"


class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    grade = models.CharField(max_length=20, blank=True)
    roll_number = models.CharField(max_length=20, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    photo = models.ImageField(upload_to='students/', blank=True, null=True)
    date_of_birth = models.DateField(null=True, blank=True)
    joined = models.DateField(auto_now_add=True)
    def __str__(self):
        return f"{self.user.get_full_name()} ({self.grade})"