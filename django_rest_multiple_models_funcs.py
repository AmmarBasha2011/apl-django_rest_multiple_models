"""مولّد تلقائياً — مكتبة django_rest_multiple_models لـ APL.

مكتبة drf_multiple_model للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية drf_multiple_model، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_REST_MULTIPLE_MODELS_FUNCS = {
    "درف_مولتيبل_موديل_ميكسينس_أساس_مولتيبل_موديل_ميكسين": "drf_multiple_model.mixins.BaseMultipleModelMixin",
    "درف_مولتيبل_موديل_ميكسينس_أساس_مولتيبل_موديل_ميكسين_أضف_إلى_ريسولتس": "drf_multiple_model.mixins.BaseMultipleModelMixin.add_to_results",
    "درف_مولتيبل_موديل_ميكسينس_أساس_مولتيبل_موديل_ميكسين_تشيك_كويري_بيانات": "drf_multiple_model.mixins.BaseMultipleModelMixin.check_query_data",
    "درف_مولتيبل_موديل_ميكسينس_أساس_مولتيبل_موديل_ميكسين_جلب_كويريليست": "drf_multiple_model.mixins.BaseMultipleModelMixin.get_querylist",
    "درف_مولتيبل_موديل_ميكسينس_أساس_مولتيبل_موديل_ميكسين_جلب_يمبتي_ريسولتس": "drf_multiple_model.mixins.BaseMultipleModelMixin.get_empty_results",
    "درف_مولتيبل_موديل_ميكسينس_أساس_مولتيبل_موديل_ميكسين_حمّل_كويريسيت": "drf_multiple_model.mixins.BaseMultipleModelMixin.load_queryset",
    "درف_مولتيبل_موديل_ميكسينس_أساس_مولتيبل_موديل_ميكسين_فورمات_ريسولتس": "drf_multiple_model.mixins.BaseMultipleModelMixin.format_results",
    "درف_مولتيبل_موديل_ميكسينس_أساس_مولتيبل_موديل_ميكسين_قائمة": "drf_multiple_model.mixins.BaseMultipleModelMixin.list",
    "درف_مولتيبل_موديل_ميكسينس_فلات_مولتيبل_موديل_ميكسين": "drf_multiple_model.mixins.FlatMultipleModelMixin",
    "درف_مولتيبل_موديل_ميكسينس_فلات_مولتيبل_موديل_ميكسين_أضف_إلى_ريسولتس": "drf_multiple_model.mixins.FlatMultipleModelMixin.add_to_results",
    "درف_مولتيبل_موديل_ميكسينس_فلات_مولتيبل_موديل_ميكسين_بريبار_سورتينج_فيلدس": "drf_multiple_model.mixins.FlatMultipleModelMixin.prepare_sorting_fields",
    "درف_مولتيبل_موديل_ميكسينس_فلات_مولتيبل_موديل_ميكسين_جلب_لابيل": "drf_multiple_model.mixins.FlatMultipleModelMixin.get_label",
    "درف_مولتيبل_موديل_ميكسينس_فلات_مولتيبل_موديل_ميكسين_رتّب_ريسولتس": "drf_multiple_model.mixins.FlatMultipleModelMixin.sort_results",
    "درف_مولتيبل_موديل_ميكسينس_فلات_مولتيبل_موديل_ميكسين_فورمات_ريسولتس": "drf_multiple_model.mixins.FlatMultipleModelMixin.format_results",
    "درف_مولتيبل_موديل_ميكسينس_فلات_مولتيبل_موديل_ميكسين_ينيتيال": "drf_multiple_model.mixins.FlatMultipleModelMixin.initial",
    "درف_مولتيبل_موديل_ميكسينس_وبجيكت_مولتيبل_موديل_ميكسين": "drf_multiple_model.mixins.ObjectMultipleModelMixin",
    "درف_مولتيبل_موديل_ميكسينس_وبجيكت_مولتيبل_موديل_ميكسين_أضف_إلى_ريسولتس": "drf_multiple_model.mixins.ObjectMultipleModelMixin.add_to_results",
    "درف_مولتيبل_موديل_ميكسينس_وبجيكت_مولتيبل_موديل_ميكسين_جلب_لابيل": "drf_multiple_model.mixins.ObjectMultipleModelMixin.get_label",
}

DJANGO_REST_MULTIPLE_MODELS_CONSTS = {
    "درف_مولتيبل_موديل_فيرسيون": "drf_multiple_model.VERSION",
}

IMPORT_MODULES = ['drf_multiple_model', 'drf_multiple_model.mixins']
IMPORT_CHECK = r"(?<![\w.])(?:drf_multiple_model)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_REST_MULTIPLE_MODELS_HELP = [
    "# django_rest_multiple_models - مكتبة drf_multiple_model للغة APL",
]

_DJANGO_REST_MULTIPLE_MODELS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_rest_multiple_models_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_REST_MULTIPLE_MODELS_CONSTS:
        return DJANGO_REST_MULTIPLE_MODELS_CONSTS[word]
    if word in DJANGO_REST_MULTIPLE_MODELS_FUNCS:
        return DJANGO_REST_MULTIPLE_MODELS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_REST_MULTIPLE_MODELS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_REST_MULTIPLE_MODELS_TOKEN.sub(_django_rest_multiple_models_replace, text)
