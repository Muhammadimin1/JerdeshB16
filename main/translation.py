from modeltranslation.translator import register, TranslationOptions
from .models import Metro, Category, ChildCategory, Ad, SocialNetwork


@register(Metro)
class MetroTranslationOptions(TranslationOptions):
    fields = ('name', 'address')


@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('name',)


@register(ChildCategory)
class ChildCategoryTranslationOptions(TranslationOptions):
    fields = ('name',)


@register(Ad)
class AdTranslationOptions(TranslationOptions):
    fields = ('title', 'description', 'address')


@register(SocialNetwork)
class SocialNetworkTranslationOptions(TranslationOptions):
    fields = ('name',)