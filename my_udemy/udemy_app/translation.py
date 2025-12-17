from .models import (Student, Teacher,StudentNetwork,
                     TeacherNetwork,Category, SubCategory,
                     Level, Language,Course, Chapter,
                     Lesson, Assignment, Exam, Questions, Option)
from modeltranslation.translator import TranslationOptions,register


@register(Student)
class StudentTranslationOptions(TranslationOptions):
    fields = ('role',)


@register(Teacher)
class TeacherTranslationOptions(TranslationOptions):
    fields = ('role', 'bio')


@register(StudentNetwork)
class StudentNetworkTranslationOptions(TranslationOptions):
    fields = ('network_name',)


@register(TeacherNetwork)
class TeacherNetworkTranslationOptions(TranslationOptions):
    fields = ('network_name',)


@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)


@register(SubCategory)
class SubCategoryTranslationOptions(TranslationOptions):
    fields = ('subcategory_name',)


@register(Level)
class LevelTranslationOptions(TranslationOptions):
    fields = ('level',)


@register(Language)
class LanguageTranslationOptions(TranslationOptions):
    fields = ('language_name',)


@register(Course)
class CourseTranslationOptions(TranslationOptions):
    fields = ('course_name', 'description')


@register(Chapter)
class ChapterTranslationOptions(TranslationOptions):
    fields = ('chapter_name',)


@register(Lesson)
class LessonTranslationOptions(TranslationOptions):
    fields = ('title',)


@register(Assignment)
class AssignmentTranslationOptions(TranslationOptions):
    fields = ('title', 'description')


@register(Exam)
class ExamTranslationOptions(TranslationOptions):
    fields = ('title',)


@register(Questions)
class QuestionsTranslationOptions(TranslationOptions):
    fields = ('question_name',)


@register(Option)
class OptionTranslationOptions(TranslationOptions):
    fields = ('option_name',)
