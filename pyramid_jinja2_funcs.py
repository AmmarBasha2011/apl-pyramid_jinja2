"""مولّد تلقائياً — مكتبة pyramid_jinja2 لـ APL.

مكتبة pyramid_jinja2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyramid_jinja2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYRAMID_JINJA2_FUNCS = {
    "بيراميد_جينجا_2_أضف_جينجا_2_رينديرير": "pyramid_jinja2.add_jinja2_renderer",
    "بيراميد_جينجا_2_أضف_جينجا_2_سيرتش_مسار": "pyramid_jinja2.add_jinja2_search_path",
    "بيراميد_جينجا_2_أضف_جينجا_2_يكستينسيون": "pyramid_jinja2.add_jinja2_extension",
    "بيراميد_جينجا_2_إنشاء_ينفيرونمينت_فروم_خيارات": "pyramid_jinja2.create_environment_from_options",
    "بيراميد_جينجا_2_تعريب_جلب_نص_غلاف": "pyramid_jinja2.i18n.GetTextWrapper",
    "بيراميد_جينجا_2_تعريب_جلب_نص_غلاف_جيتيكست": "pyramid_jinja2.i18n.GetTextWrapper.gettext",
    "بيراميد_جينجا_2_تعريب_جلب_نص_غلاف_نجيتيكست": "pyramid_jinja2.i18n.GetTextWrapper.ngettext",
    "بيراميد_جينجا_2_جلب_جينجا_2_ينفيرونمينت": "pyramid_jinja2.get_jinja2_environment",
    "بيراميد_جينجا_2_جينجا_2_تيمبلات_رينديرير": "pyramid_jinja2.Jinja2TemplateRenderer",
    "بيراميد_جينجا_2_جينجا_2_رينديرير_فاكتوري": "pyramid_jinja2.Jinja2RendererFactory",
    "بيراميد_جينجا_2_رينديرير_فاكتوري": "pyramid_jinja2.renderer_factory",
    "بيراميد_جينجا_2_سمارت_اسيت_سبيك_لودير": "pyramid_jinja2.SmartAssetSpecLoader",
    "بيراميد_جينجا_2_سمارت_اسيت_سبيك_لودير_جلب_ساورك": "pyramid_jinja2.SmartAssetSpecLoader.get_source",
    "بيراميد_جينجا_2_سمارت_اسيت_سبيك_لودير_قائمة_تيمبلاتيس": "pyramid_jinja2.SmartAssetSpecLoader.list_templates",
    "بيراميد_جينجا_2_سيتينجس_بارس_لودير_خيارات_فروم_سيتينجس": "pyramid_jinja2.settings.parse_loader_options_from_settings",
    "بيراميد_جينجا_2_سيتينجس_بارس_مولتيلين": "pyramid_jinja2.settings.parse_multiline",
    "بيراميد_جينجا_2_سيتينجس_بارس_ناميد_اسيتسبيكس": "pyramid_jinja2.settings.parse_named_assetspecs",
    "بيراميد_جينجا_2_سيتينجس_بارس_ونديفينيد": "pyramid_jinja2.settings.parse_undefined",
    "بيراميد_جينجا_2_سيتينجس_بارس_ينف_خيارات_فروم_سيتينجس": "pyramid_jinja2.settings.parse_env_options_from_settings",
    "بيراميد_جينجا_2_سيتينجس_سبليتلينيس": "pyramid_jinja2.settings.splitlines",
    "بيراميد_جينجا_2_فيلتيرس_راوت_مسار_صفّي": "pyramid_jinja2.filters.route_path_filter",
    "بيراميد_جينجا_2_فيلتيرس_راوت_ورل_صفّي": "pyramid_jinja2.filters.route_url_filter",
    "بيراميد_جينجا_2_فيلتيرس_ريساورك_ورل_صفّي": "pyramid_jinja2.filters.resource_url_filter",
    "بيراميد_جينجا_2_فيلتيرس_ستاتيك_مسار_صفّي": "pyramid_jinja2.filters.static_path_filter",
    "بيراميد_جينجا_2_فيلتيرس_ستاتيك_ورل_صفّي": "pyramid_jinja2.filters.static_url_filter",
    "بيراميد_جينجا_2_فيلتيرس_موديل_مسار_صفّي": "pyramid_jinja2.filters.model_path_filter",
    "بيراميد_جينجا_2_فيلتيرس_موديل_ورل_صفّي": "pyramid_jinja2.filters.model_url_filter",
    "بيراميد_جينجا_2_ملف_معلومات": "pyramid_jinja2.FileInfo",
    "بيراميد_جينجا_2_ملف_معلومات_افتح_يف_يكسيستس": "pyramid_jinja2.FileInfo.open_if_exists",
    "بيراميد_جينجا_2_ملف_معلومات_جيتمتيم": "pyramid_jinja2.FileInfo.getmtime",
    "بيراميد_جينجا_2_ملف_معلومات_وبتودات": "pyramid_jinja2.FileInfo.uptodate",
    "بيراميد_جينجا_2_ينفيرونمينت": "pyramid_jinja2.Environment",
    "بيراميد_جينجا_2_ينفيرونمينت_اربط_مسار": "pyramid_jinja2.Environment.join_path",
    "بيراميد_جينجا_2_ينكلوديم": "pyramid_jinja2.includeme",
}

PYRAMID_JINJA2_CONSTS = {
    "بيراميد_جينجا_2_ENV_إعداد_PHASE": "pyramid_jinja2.ENV_CONFIG_PHASE",
    "بيراميد_جينجا_2_بارينت_ريلاتيف_DELIM": "pyramid_jinja2.PARENT_RELATIVE_DELIM",
    "بيراميد_جينجا_2_يكستراس_إعداد_PHASE": "pyramid_jinja2.EXTRAS_CONFIG_PHASE",
}

IMPORT_MODULES = ['pyramid_jinja2', 'pyramid_jinja2.filters', 'pyramid_jinja2.i18n', 'pyramid_jinja2.settings']
IMPORT_CHECK = r"(?<![\w.])(?:pyramid_jinja2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYRAMID_JINJA2_HELP = [
    "# pyramid_jinja2 - مكتبة pyramid_jinja2 للغة APL",
]

_PYRAMID_JINJA2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyramid_jinja2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYRAMID_JINJA2_CONSTS:
        return PYRAMID_JINJA2_CONSTS[word]
    if word in PYRAMID_JINJA2_FUNCS:
        return PYRAMID_JINJA2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYRAMID_JINJA2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYRAMID_JINJA2_TOKEN.sub(_pyramid_jinja2_replace, text)
