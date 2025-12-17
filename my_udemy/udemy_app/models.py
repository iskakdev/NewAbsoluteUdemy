from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField
from django.db.models import Q


UserRoleChoices = (
    ('student', 'student'),
    ('teacher', 'teacher'))


class UserProfile(AbstractUser):
    profile_picture = models.ImageField(upload_to='user_images/', null=True, blank=True)


class Student(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)
    age = models.PositiveIntegerField(validators=[MinValueValidator(18), MaxValueValidator(80)])
    phone_number = PhoneNumberField()
    role = models.CharField(max_length=32, choices=UserRoleChoices, default='student')

    def __str__(self):
        return f'{self.user.first_name} {self.user.last_name}'


class Teacher(UserProfile):
    role = models.CharField(max_length=32, choices=UserRoleChoices, default='teacher')
    bio = models.TextField(null=True, blank=True)

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'


class StudentNetwork(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    network_name = models.CharField(max_length=64)
    network_url = models.URLField()

    def __str__(self):
        return self.network_name


class TeacherNetwork(models.Model):
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    network_name = models.CharField(max_length=64)
    network_url = models.URLField()

    def __str__(self):
        return self.network_name


class Category(models.Model):
    category_name = models.CharField(max_length=64, unique=True)

    def __str__(self):
        return self.category_name


class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    subcategory_name = models.CharField(max_length=64, unique=True)

    def __str__(self):
        return f'{self.category}, {self.subcategory_name}'


class Level(models.Model):
    LevelChoices = (
    ('elementary', 'elementary'),
    ('average', 'average'),
    ('advanced', 'advanced'))
    level = models.CharField(max_length=32, choices=LevelChoices)

    def __str__(self):
        return f'{self.level}'


class Language(models.Model):
    language_name = models.CharField(max_length=64, unique=True)

    def __str__(self):
        return self.language_name


class Course(models.Model):
    subcategory = models.ManyToManyField(SubCategory)
    course_name = models.CharField(max_length=64)
    description = models.TextField()
    level = models.ForeignKey(Level, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_by = models.ForeignKey(UserProfile, on_delete=models.CASCADE, verbose_name='Автор')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    course_image = models.ImageField(upload_to='course_images/')
    language = models.ForeignKey(Language, on_delete=models.CASCADE)
    is_certificate = models.BooleanField(default=False)

    def __str__(self):
        return self.course_name


class Chapter(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    chapter_name = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.course}, {self.chapter_name}'



class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE)
    lesson_image = models.ImageField(upload_to='lesson_images/')
    title = models.CharField(max_length=64)

    lesson_file = models.FileField(
        upload_to='lesson_files/',
        null=True,
        blank=True
    )
    lesson_video = models.FileField(
        upload_to='lesson_videos/',
        null=True,
        blank=True
    )

    content = models.TextField()

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=~(
                    (Q(lesson_file__isnull=True) | Q(lesson_file='')) &
                    (Q(lesson_video__isnull=True) | Q(lesson_video=''))
                ),
                name='lesson_file_or_video_required'
            )
        ]

    def __str__(self):
        return f'{self.chapter}, {self.title}'


class Assignment(models.Model):
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    title = models.CharField(max_length=64)
    description = models.TextField()
    due_date = models.DateTimeField(verbose_name='Дедлайн')
    students = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.lesson}, {self.title}'


class Exam(models.Model):
    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE)
    title = models.CharField(max_length=64)
    passing_score = models.PositiveIntegerField()
    duration = models.DurationField()

    def __str__(self):
        return f'{self.chapter}, {self.title}'


class Questions(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    question_name = models.CharField(max_length=150)
    score = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)])

    def __str__(self):
        return f'{self.exam}, {self.question_name}'


class Option(models.Model):
    question = models.ForeignKey(Questions, on_delete=models.CASCADE, related_name='options')
    option_name = models.CharField(max_length=150, verbose_name='Вариант')
    option_type = models.BooleanField(default=False)

    def __str__(self):
        return self.option_name


class Certificate(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    issued_date = models.DateField(auto_now_add=True)
    certificate_url = models.FileField(upload_to='certificates/')

    def __str__(self):
        return f'{self.student}, {self.course}'


class Review(models.Model):
    user = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField()
    created_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.user}, {self.course}, {self.rating}'


class ReviewLike(models.Model):
    review = models.ForeignKey(Review, on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    like = models.BooleanField(null=True, blank=True)
    dislike = models.BooleanField(null=True, blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=~(
                    (Q(like__isnull=True) | Q(like='')) &
                    (Q(dislike__isnull=True) | Q(dislike=''))
                ),
                name='лайк или дизлайк не должны быть пустым'
            )
        ]

    def __str__(self):
        return f'{self.student}'
