"""مولّد تلقائياً — مكتبة bandit_sarif_formatter لـ APL.

مكتبة bandit_sarif_formatter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bandit_sarif_formatter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BANDIT_SARIF_FORMATTER_FUNCS = {
    "بانديت_ساريف_فورماتير_ساريف_وبجيكت_موديل_ارتيفاكت_كونتينت": "bandit_sarif_formatter.sarif_object_model.ArtifactContent",
    "بانديت_ساريف_فورماتير_ساريف_وبجيكت_موديل_ارتيفاكت_لوكاتيون": "bandit_sarif_formatter.sarif_object_model.ArtifactLocation",
    "بانديت_ساريف_فورماتير_ساريف_وبجيكت_موديل_تول": "bandit_sarif_formatter.sarif_object_model.Tool",
    "بانديت_ساريف_فورماتير_ساريف_وبجيكت_موديل_تول_كومبونينت": "bandit_sarif_formatter.sarif_object_model.ToolComponent",
    "بانديت_ساريف_فورماتير_ساريف_وبجيكت_موديل_ريبورتينج_ديسكريبتور": "bandit_sarif_formatter.sarif_object_model.ReportingDescriptor",
    "بانديت_ساريف_فورماتير_ساريف_وبجيكت_موديل_ريجيون": "bandit_sarif_formatter.sarif_object_model.Region",
    "بانديت_ساريف_فورماتير_ساريف_وبجيكت_موديل_ساريف_سجل": "bandit_sarif_formatter.sarif_object_model.SarifLog",
    "بانديت_ساريف_فورماتير_ساريف_وبجيكت_موديل_شغّل": "bandit_sarif_formatter.sarif_object_model.Run",
    "بانديت_ساريف_فورماتير_ساريف_وبجيكت_موديل_فيسيكال_لوكاتيون": "bandit_sarif_formatter.sarif_object_model.PhysicalLocation",
    "بانديت_ساريف_فورماتير_ساريف_وبجيكت_موديل_لوكاتيون": "bandit_sarif_formatter.sarif_object_model.Location",
    "بانديت_ساريف_فورماتير_ساريف_وبجيكت_موديل_ميساج": "bandit_sarif_formatter.sarif_object_model.Message",
    "بانديت_ساريف_فورماتير_ساريف_وبجيكت_موديل_نتيجة": "bandit_sarif_formatter.sarif_object_model.Result",
    "بانديت_ساريف_فورماتير_ساريف_وبجيكت_موديل_نوتيفيكاتيون": "bandit_sarif_formatter.sarif_object_model.Notification",
    "بانديت_ساريف_فورماتير_ساريف_وبجيكت_موديل_ينفوكاتيون": "bandit_sarif_formatter.sarif_object_model.Invocation",
    "بانديت_ساريف_فورماتير_سيرياليزاتيون_إلى_جسون": "bandit_sarif_formatter.serialization.to_json",
    "بانديت_ساريف_فورماتير_سيرياليزاتيون_جينيراتيد_كلاس_سيرياليزير": "bandit_sarif_formatter.serialization.generated_class_serializer",
}

BANDIT_SARIF_FORMATTER_CONSTS = {
    "بانديت_ساريف_فورماتير_ساريف_وبجيكت_موديل_LEVEL_ERROR": "bandit_sarif_formatter.sarif_object_model.LEVEL_ERROR",
    "بانديت_ساريف_فورماتير_ساريف_وبجيكت_موديل_LEVEL_NOTE": "bandit_sarif_formatter.sarif_object_model.LEVEL_NOTE",
    "بانديت_ساريف_فورماتير_ساريف_وبجيكت_موديل_LEVEL_وارنينج": "bandit_sarif_formatter.sarif_object_model.LEVEL_WARNING",
}

IMPORT_MODULES = ['bandit_sarif_formatter', 'bandit_sarif_formatter.sarif_object_model', 'bandit_sarif_formatter.serialization']
IMPORT_CHECK = r"(?<![\w.])(?:bandit_sarif_formatter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BANDIT_SARIF_FORMATTER_HELP = [
    "# bandit_sarif_formatter - مكتبة bandit_sarif_formatter للغة APL",
]

_BANDIT_SARIF_FORMATTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bandit_sarif_formatter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BANDIT_SARIF_FORMATTER_CONSTS:
        return BANDIT_SARIF_FORMATTER_CONSTS[word]
    if word in BANDIT_SARIF_FORMATTER_FUNCS:
        return BANDIT_SARIF_FORMATTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BANDIT_SARIF_FORMATTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BANDIT_SARIF_FORMATTER_TOKEN.sub(_bandit_sarif_formatter_replace, text)
