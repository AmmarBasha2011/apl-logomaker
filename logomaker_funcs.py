"""مولّد تلقائياً — مكتبة logomaker لـ APL.

مكتبة logomaker للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية logomaker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOGOMAKER_FUNCS = {
    "لوجوماكير_ديمو": "logomaker.demo",
    "لوجوماكير_سرك_جليف_جليف": "logomaker.src.Glyph.Glyph",
    "لوجوماكير_سرك_جليف_جليف_دراو": "logomaker.src.Glyph.Glyph.draw",
    "لوجوماكير_سرك_جليف_جليف_ضبط_اتريبوتيس": "logomaker.src.Glyph.Glyph.set_attributes",
    "لوجوماكير_سرك_جليف_قائمة_فونت_ناميس": "logomaker.src.Glyph.list_font_names",
    "لوجوماكير_سرك_خطأ_هاندلينج_تشيك": "logomaker.src.error_handling.check",
    "لوجوماكير_سرك_خطأ_هاندلينج_ديبوج_نتيجة": "logomaker.src.error_handling.DebugResult",
    "لوجوماكير_سرك_خطأ_هاندلينج_لوجوماكير_خطأ": "logomaker.src.error_handling.LogomakerError",
    "لوجوماكير_سرك_خطأ_هاندلينج_هاندل_يرورس": "logomaker.src.error_handling.handle_errors",
    "لوجوماكير_سرك_فاليدات_فاليدات_بروبابيليتي_مات": "logomaker.src.validate.validate_probability_mat",
    "لوجوماكير_سرك_فاليدات_فاليدات_ماتريكس": "logomaker.src.validate.validate_matrix",
    "لوجوماكير_سرك_فاليدات_فاليدات_نوميريك": "logomaker.src.validate.validate_numeric",
    "لوجوماكير_سرك_كولورس_جلب_رجب": "logomaker.src.colors.get_rgb",
    "لوجوماكير_سرك_كولورس_جلب_كولور_قاموس": "logomaker.src.colors.get_color_dict",
    "لوجوماكير_سرك_كولورس_قائمة_كولور_ستشيميس": "logomaker.src.colors.list_color_schemes",
    "لوجوماكير_سرك_لوجو_لوجو": "logomaker.src.Logo.Logo",
    "لوجوماكير_سرك_لوجو_لوجو_دراو": "logomaker.src.Logo.Logo.draw",
    "لوجوماكير_سرك_لوجو_لوجو_دراو_باسيلين": "logomaker.src.Logo.Logo.draw_baseline",
    "لوجوماكير_سرك_لوجو_لوجو_ستيل_جليفس": "logomaker.src.Logo.Logo.style_glyphs",
    "لوجوماكير_سرك_لوجو_لوجو_ستيل_جليفس_بيلو": "logomaker.src.Logo.Logo.style_glyphs_below",
    "لوجوماكير_سرك_لوجو_لوجو_ستيل_جليفس_ين_تسلسل": "logomaker.src.Logo.Logo.style_glyphs_in_sequence",
    "لوجوماكير_سرك_لوجو_لوجو_ستيل_سبينيس": "logomaker.src.Logo.Logo.style_spines",
    "لوجوماكير_سرك_لوجو_لوجو_ستيل_سينجل_جليف": "logomaker.src.Logo.Logo.style_single_glyph",
    "لوجوماكير_سرك_لوجو_لوجو_ستيل_كستيكس": "logomaker.src.Logo.Logo.style_xticks",
    "لوجوماكير_سرك_لوجو_لوجو_فاد_جليفس_ين_بروبابيليتي_لوجو": "logomaker.src.Logo.Logo.fade_glyphs_in_probability_logo",
    "لوجوماكير_سرك_لوجو_لوجو_هيغليغت_بوسيتيون": "logomaker.src.Logo.Logo.highlight_position",
    "لوجوماكير_سرك_لوجو_لوجو_هيغليغت_بوسيتيون_مدى": "logomaker.src.Logo.Logo.highlight_position_range",
    "لوجوماكير_سرك_ماتريكس_اليجنمينت_إلى_ماتريكس": "logomaker.src.matrix.alignment_to_matrix",
    "لوجوماكير_سرك_ماتريكس_ترانسفورم_ماتريكس": "logomaker.src.matrix.transform_matrix",
    "لوجوماكير_سرك_ماتريكس_تسلسل_إلى_ماتريكس": "logomaker.src.matrix.sequence_to_matrix",
    "لوجوماكير_سرك_ماتريكس_سالينسي_إلى_ماتريكس": "logomaker.src.matrix.saliency_to_matrix",
    "لوجوماكير_سرك_يكسامبليس_افتح_يكسامبل_داتافيل": "logomaker.src.examples.open_example_datafile",
    "لوجوماكير_سرك_يكسامبليس_جلب_يكسامبل_ماتريكس": "logomaker.src.examples.get_example_matrix",
    "لوجوماكير_سرك_يكسامبليس_قائمة_يكسامبل_داتافيليس": "logomaker.src.examples.list_example_datafiles",
    "لوجوماكير_سرك_يكسامبليس_قائمة_يكسامبل_ماتريسيس": "logomaker.src.examples.list_example_matrices",
}

LOGOMAKER_CONSTS = {
    "لوجوماكير_سرك_ماتريكس_SMALL": "logomaker.src.matrix.SMALL",
}

IMPORT_MODULES = ['logomaker', 'logomaker.src.Glyph', 'logomaker.src.Logo', 'logomaker.src.colors', 'logomaker.src.error_handling', 'logomaker.src.examples', 'logomaker.src.matrix', 'logomaker.src.validate']
IMPORT_CHECK = r"(?<![\w.])(?:logomaker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOGOMAKER_HELP = [
    "# logomaker - مكتبة logomaker للغة APL",
]

_LOGOMAKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _logomaker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOGOMAKER_CONSTS:
        return LOGOMAKER_CONSTS[word]
    if word in LOGOMAKER_FUNCS:
        return LOGOMAKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOGOMAKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOGOMAKER_TOKEN.sub(_logomaker_replace, text)
