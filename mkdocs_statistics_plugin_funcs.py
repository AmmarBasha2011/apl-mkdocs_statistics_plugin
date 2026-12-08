"""مولّد تلقائياً — مكتبة mkdocs_statistics_plugin لـ APL.

مكتبة mkdocs_statistics_plugin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_statistics_plugin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_STATISTICS_PLUGIN_FUNCS = {
    "مكدوكس_إحصاءات_بلوجين_بلوجين_إحصاءات_بلوجين": "mkdocs_statistics_plugin.plugin.StatisticsPlugin",
    "مكدوكس_إحصاءات_بلوجين_بلوجين_إحصاءات_بلوجين_عند_إعداد": "mkdocs_statistics_plugin.plugin.StatisticsPlugin.on_config",
    "مكدوكس_إحصاءات_بلوجين_بلوجين_إحصاءات_بلوجين_عند_باج_ماركدون": "mkdocs_statistics_plugin.plugin.StatisticsPlugin.on_page_markdown",
    "مكدوكس_إحصاءات_بلوجين_بلوجين_إحصاءات_بلوجين_عند_ستارتوب": "mkdocs_statistics_plugin.plugin.StatisticsPlugin.on_startup",
    "مكدوكس_إحصاءات_بلوجين_بلوجين_إحصاءات_بلوجين_عند_فيليس": "mkdocs_statistics_plugin.plugin.StatisticsPlugin.on_files",
}

MKDOCS_STATISTICS_PLUGIN_CONSTS = {
    "مكدوكس_إحصاءات_بلوجين_بلوجين_بلوجين_DIR": "mkdocs_statistics_plugin.plugin.PLUGIN_DIR",
    "مكدوكس_إحصاءات_بلوجين_بلوجين_تيمبلات_DIR": "mkdocs_statistics_plugin.plugin.TEMPLATE_DIR",
}

IMPORT_MODULES = ['mkdocs_statistics_plugin', 'mkdocs_statistics_plugin.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_statistics_plugin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_STATISTICS_PLUGIN_HELP = [
    "# mkdocs_statistics_plugin - مكتبة mkdocs_statistics_plugin للغة APL",
]

_MKDOCS_STATISTICS_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_statistics_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_STATISTICS_PLUGIN_CONSTS:
        return MKDOCS_STATISTICS_PLUGIN_CONSTS[word]
    if word in MKDOCS_STATISTICS_PLUGIN_FUNCS:
        return MKDOCS_STATISTICS_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_STATISTICS_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_STATISTICS_PLUGIN_TOKEN.sub(_mkdocs_statistics_plugin_replace, text)
