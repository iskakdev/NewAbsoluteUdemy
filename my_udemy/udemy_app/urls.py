from django.urls import path, include
from .views import (UserProfileViewSet, StudentViewSet, TeacherViewSet,
                    StudentNetworkViewSet, TeacherNetworkViewSet,
                    CategoryViewSet, SubCategoryViewSet, LevelViewSet,
                    LanguageViewSet, CourseViewSet, ChapterViewSet,
                    LessonViewSet, AssignmentViewSet, ExamViewSet,
                    QuestionsViewSet, OptionViewSet, CertificateViewSet,
                    ReviewViewSet, ReviewLikeViewSet)
from rest_framework import routers
router = routers.DefaultRouter()
router.register(r'users', UserProfileViewSet)
router.register(r'student', StudentViewSet)
router.register(r'teacher', TeacherViewSet)
router.register(r'student_network', StudentNetworkViewSet)
router.register(r'teacher_network', TeacherNetworkViewSet)
router.register(r'category', CategoryViewSet)
router.register(r'sub_category', SubCategoryViewSet)
router.register(r'level', LevelViewSet)
router.register(r'lesson', LessonViewSet)
router.register(r'assignment', AssignmentViewSet)
router.register(r'exam', ExamViewSet)
router.register(r'question', QuestionsViewSet)
router.register(r'option', OptionViewSet)
router.register(r'certificate', CertificateViewSet)
router.register(r'review', ReviewViewSet)
router.register(r'review_like', ReviewLikeViewSet)


urlpatterns = [
    path('', include(router.urls)),
]