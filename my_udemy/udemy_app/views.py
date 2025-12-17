from django.shortcuts import render
from .models import (UserProfile, Student, Teacher,
                     StudentNetwork, TeacherNetwork,
                     Category, SubCategory, Level, Language,
                     Course, Chapter, Lesson, Assignment,
                     Exam, Questions, Option, Certificate,
                     Review, ReviewLike)
from .serializers import (UserProfileSerializers, StudentSerializers,
                          TeacherSerializers, StudentNetworkSerializers,
                          TeacherNetworkSerializers, CategorySerializers,
                          SubCategorySerializers, LevelSerializers,
                          LanguageSerializers, CourseSerializers,
                          ChapterSerializers, LessonSerializers,
                          AssignmentSerializers, ExamSerializers,
                          QuestionsSerializers, OptionSerializers,
                          CertificateSerializers, ReviewSerializers,
                          ReviewLikeSerializers)
from rest_framework import viewsets


class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializers


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializers


class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializers


class StudentNetworkViewSet(viewsets.ModelViewSet):
    queryset = StudentNetwork.objects.all()
    serializer_class = StudentNetworkSerializers


class TeacherNetworkViewSet(viewsets.ModelViewSet):
    queryset = TeacherNetwork.objects.all()
    serializer_class = TeacherNetworkSerializers


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers


class SubCategoryViewSet(viewsets.ModelViewSet):
    queryset = SubCategory.objects.all()
    serializer_class = SubCategorySerializers


class LevelViewSet(viewsets.ModelViewSet):
    queryset = Level.objects.all()
    serializer_class = LevelSerializers


class LanguageViewSet(viewsets.ModelViewSet):
    queryset = Language.objects.all()
    serializer_class = LanguageSerializers


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializers


class ChapterViewSet(viewsets.ModelViewSet):
    queryset = Chapter.objects.all()
    serializer_class = ChapterSerializers


class LessonViewSet(viewsets.ModelViewSet):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializers


class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializers


class ExamViewSet(viewsets.ModelViewSet):
    queryset = Exam.objects.all()
    serializer_class = ExamSerializers


class QuestionsViewSet(viewsets.ModelViewSet):
    queryset = Questions.objects.all()
    serializer_class = QuestionsSerializers


class OptionViewSet(viewsets.ModelViewSet):
    queryset = Option.objects.all()
    serializer_class = OptionSerializers


class CertificateViewSet(viewsets.ModelViewSet):
    queryset = Certificate.objects.all()
    serializer_class = CertificateSerializers


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers


class ReviewLikeViewSet(viewsets.ModelViewSet):
    queryset = ReviewLike.objects.all()
    serializer_class = ReviewLikeSerializers
