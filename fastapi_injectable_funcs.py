"""مولّد تلقائياً — مكتبة fastapi_injectable لـ APL.

مكتبة fastapi_injectable للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_injectable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_INJECTABLE_FUNCS = {
    "فاستابي_ينجيكتابل_استثناء_ديبيندينسي_كلينوب_خطأ": "fastapi_injectable.exception.DependencyCleanupError",
    "فاستابي_ينجيكتابل_استثناء_شغّل_كوراوتين_تزامن_أقصى_ريتريس_خطأ": "fastapi_injectable.exception.RunCoroutineSyncMaxRetriesError",
    "فاستابي_ينجيكتابل_استثناء_فاست_API_كومباتيبيليتي_خطأ": "fastapi_injectable.exception.FastAPICompatibilityError",
    "فاستابي_ينجيكتابل_اسينك_يكسيت_ستاك_اسينك_يكسيت_ستاك_ماناجير": "fastapi_injectable.async_exit_stack.AsyncExitStackManager",
    "فاستابي_ينجيكتابل_اسينك_يكسيت_ستاك_اسينك_يكسيت_ستاك_ماناجير_جلب_ستاك": "fastapi_injectable.async_exit_stack.AsyncExitStackManager.get_stack",
    "فاستابي_ينجيكتابل_اسينك_يكسيت_ستاك_اسينك_يكسيت_ستاك_ماناجير_كلينوب_ستاك": "fastapi_injectable.async_exit_stack.AsyncExitStackManager.cleanup_stack",
    "فاستابي_ينجيكتابل_اسينك_يكسيت_ستاك_اسينك_يكسيت_ستاك_ماناجير_كلينوب_كل_ستاكس": "fastapi_injectable.async_exit_stack.AsyncExitStackManager.cleanup_all_stacks",
    "فاستابي_ينجيكتابل_بيتيست_بلوجين_بيتيست_ادوبتيون": "fastapi_injectable.pytest_plugin.pytest_addoption",
    "فاستابي_ينجيكتابل_بيتيست_بلوجين_ريسيت_ينجيكتابل_حالة": "fastapi_injectable.pytest_plugin.reset_injectable_state",
    "فاستابي_ينجيكتابل_بيتيست_بلوجين_ينجيكتابل_كلينوب": "fastapi_injectable.pytest_plugin.injectable_cleanup",
    "فاستابي_ينجيكتابل_تسجيل_ريسيت_لوجير_هاندليرس": "fastapi_injectable.logging.reset_logger_handlers",
    "فاستابي_ينجيكتابل_تسجيل_كونفيجور_تسجيل": "fastapi_injectable.logging.configure_logging",
    "فاستابي_ينجيكتابل_ذاكرة_مؤقتة_ديبيندينسي_ذاكرة_مؤقتة": "fastapi_injectable.cache.DependencyCache",
    "فاستابي_ينجيكتابل_ذاكرة_مؤقتة_ديبيندينسي_ذاكرة_مؤقتة_امسح": "fastapi_injectable.cache.DependencyCache.clear",
    "فاستابي_ينجيكتابل_ذاكرة_مؤقتة_ديبيندينسي_ذاكرة_مؤقتة_جلب": "fastapi_injectable.cache.DependencyCache.get",
    "فاستابي_ينجيكتابل_سكوب_ينجيكتابل_سكوب": "fastapi_injectable.scope.InjectableScope",
    "فاستابي_ينجيكتابل_سكوب_ينجيكتابل_سكوب_2": "fastapi_injectable.scope.injectable_scope",
    "فاستابي_ينجيكتابل_سكوب_ينجيكتابل_سكوب_جلب_ذاكرة_مؤقتة": "fastapi_injectable.scope.InjectableScope.get_cache",
    "فاستابي_ينجيكتابل_كونكورينسي_شغّل_كوراوتين_تزامن": "fastapi_injectable.concurrency.run_coroutine_sync",
    "فاستابي_ينجيكتابل_كونكورينسي_لوب_ماناجير": "fastapi_injectable.concurrency.LoopManager",
    "فاستابي_ينجيكتابل_كونكورينسي_لوب_ماناجير_جلب_لوب": "fastapi_injectable.concurrency.LoopManager.get_loop",
    "فاستابي_ينجيكتابل_كونكورينسي_لوب_ماناجير_شغّل_ين_لوب": "fastapi_injectable.concurrency.LoopManager.run_in_loop",
    "فاستابي_ينجيكتابل_كونكورينسي_لوب_ماناجير_شوتدون": "fastapi_injectable.concurrency.LoopManager.shutdown",
    "فاستابي_ينجيكتابل_كونكورينسي_لوب_ماناجير_ضبط_لوب_ستراتيجي": "fastapi_injectable.concurrency.LoopManager.set_loop_strategy",
    "فاستابي_ينجيكتابل_كونكورينسي_لوب_ماناجير_ين_لوب": "fastapi_injectable.concurrency.LoopManager.in_loop",
    "فاستابي_ينجيكتابل_مزخرف_ضبط_وريجينال_فونك": "fastapi_injectable.decorator.set_original_func",
    "فاستابي_ينجيكتابل_مزخرف_ينجيكتابل": "fastapi_injectable.decorator.injectable",
    "فاستابي_ينجيكتابل_مين_ريجيستير_اب": "fastapi_injectable.main.register_app",
    "فاستابي_ينجيكتابل_مين_ريسولف_ديبيندينسيس": "fastapi_injectable.main.resolve_dependencies",
    "فاستابي_ينجيكتابل_وتيل_اسينك_جلب_ينجيكتيد_وبج": "fastapi_injectable.util.async_get_injected_obj",
    "فاستابي_ينجيكتابل_وتيل_امسح_ديبيندينسي_ذاكرة_مؤقتة": "fastapi_injectable.util.clear_dependency_cache",
    "فاستابي_ينجيكتابل_وتيل_جلب_ينجيكتيد_وبج": "fastapi_injectable.util.get_injected_obj",
    "فاستابي_ينجيكتابل_وتيل_سيتوب_جراسيفول_شوتدون": "fastapi_injectable.util.setup_graceful_shutdown",
    "فاستابي_ينجيكتابل_وتيل_كلينوب_كل_يكسيت_ستاكس": "fastapi_injectable.util.cleanup_all_exit_stacks",
    "فاستابي_ينجيكتابل_وتيل_كلينوب_يكسيت_ستاك_من_فونك": "fastapi_injectable.util.cleanup_exit_stack_of_func",
}

FASTAPI_INJECTABLE_CONSTS = {
    "فاستابي_ينجيكتابل_سكوب_TYPE_تشيكينج": "fastapi_injectable.scope.TYPE_CHECKING",
    "فاستابي_ينجيكتابل_مزخرف_TYPE_تشيكينج": "fastapi_injectable.decorator.TYPE_CHECKING",
}

IMPORT_MODULES = ['fastapi_injectable', 'fastapi_injectable.async_exit_stack', 'fastapi_injectable.cache', 'fastapi_injectable.concurrency', 'fastapi_injectable.decorator', 'fastapi_injectable.exception', 'fastapi_injectable.logging', 'fastapi_injectable.main', 'fastapi_injectable.pytest_plugin', 'fastapi_injectable.scope', 'fastapi_injectable.util']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_injectable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_INJECTABLE_HELP = [
    "# fastapi_injectable - مكتبة fastapi_injectable للغة APL",
]

_FASTAPI_INJECTABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_injectable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_INJECTABLE_CONSTS:
        return FASTAPI_INJECTABLE_CONSTS[word]
    if word in FASTAPI_INJECTABLE_FUNCS:
        return FASTAPI_INJECTABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_INJECTABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_INJECTABLE_TOKEN.sub(_fastapi_injectable_replace, text)
