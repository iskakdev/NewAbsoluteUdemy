from rest_framework import serializers
from .models import (UserProfile, Student, Teacher,
                     StudentNetwork, TeacherNetwork,
                     Category, SubCategory, Level, Language,
                     Course, Chapter, Lesson, Assignment,
                     Exam, Questions, Option, Certificate,
                     Review, ReviewLike)


class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class StudentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'


class TeacherSerializers(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'


class StudentNetworkSerializers(serializers.ModelSerializer):
    class Meta:
        model = StudentNetwork
        fields = '__all__'


class TeacherNetworkSerializers(serializers.ModelSerializer):
    class Meta:
        model = TeacherNetwork
        fields = '__all__'


class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class SubCategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = '__all__'


class LevelSerializers(serializers.ModelSerializer):
    class Meta:
        model = Level
        fields = '__all__'


class LanguageSerializers(serializers.ModelSerializer):
    class Meta:
        model = Language
        fields = '__all__'


class CourseSerializers(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'


class ChapterSerializers(serializers.ModelSerializer):
    class Meta:
        model = Chapter
        fields = '__all__'


class LessonSerializers(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = '__all__'


class AssignmentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = '__all__'


class ExamSerializers(serializers.ModelSerializer):
    class Meta:
        model = Exam
        fields = '__all__'


class QuestionsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Questions
        fields = '__all__'


class OptionSerializers(serializers.ModelSerializer):
    class Meta:
        model = Option
        fields = '__all__'


class CertificateSerializers(serializers.ModelSerializer):
    class Meta:
        model = Certificate
        fields = '__all__'


class ReviewSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'


class ReviewLikeSerializers(serializers.ModelSerializer):
    class Meta:
        model = ReviewLike
        fields = '__all__'
