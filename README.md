# مكتبة fastapi_injectable للغة APL

مكتبة fastapi_injectable للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fastapi_injectable`.

## التثبيت

```
عمار مكتبة تحميل fastapi_injectable
```

أو من داخل مشروعك:

```apl
استورد fastapi_injectable
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fastapi_injectable`، فلازم تكون متسطبة:

```
pip install fastapi-injectable
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 35، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاستابي_ينجيكتابل_استثناء_ديبيندينسي_كلينوب_خطأ` | `fastapi_injectable.exception.DependencyCleanupError` | دالة |
| `فاستابي_ينجيكتابل_استثناء_شغّل_كوراوتين_تزامن_أقصى_ريتريس_خطأ` | `fastapi_injectable.exception.RunCoroutineSyncMaxRetriesError` | دالة |
| `فاستابي_ينجيكتابل_استثناء_فاست_API_كومباتيبيليتي_خطأ` | `fastapi_injectable.exception.FastAPICompatibilityError` | دالة |
| `فاستابي_ينجيكتابل_اسينك_يكسيت_ستاك_اسينك_يكسيت_ستاك_ماناجير` | `fastapi_injectable.async_exit_stack.AsyncExitStackManager` | دالة |
| `فاستابي_ينجيكتابل_اسينك_يكسيت_ستاك_اسينك_يكسيت_ستاك_ماناجير_جلب_ستاك` | `fastapi_injectable.async_exit_stack.AsyncExitStackManager.get_stack` | دالة |
| `فاستابي_ينجيكتابل_اسينك_يكسيت_ستاك_اسينك_يكسيت_ستاك_ماناجير_كلينوب_ستاك` | `fastapi_injectable.async_exit_stack.AsyncExitStackManager.cleanup_stack` | دالة |
| `فاستابي_ينجيكتابل_اسينك_يكسيت_ستاك_اسينك_يكسيت_ستاك_ماناجير_كلينوب_كل_ستاكس` | `fastapi_injectable.async_exit_stack.AsyncExitStackManager.cleanup_all_stacks` | دالة |
| `فاستابي_ينجيكتابل_بيتيست_بلوجين_بيتيست_ادوبتيون` | `fastapi_injectable.pytest_plugin.pytest_addoption` | دالة |
| `فاستابي_ينجيكتابل_بيتيست_بلوجين_ريسيت_ينجيكتابل_حالة` | `fastapi_injectable.pytest_plugin.reset_injectable_state` | دالة |
| `فاستابي_ينجيكتابل_بيتيست_بلوجين_ينجيكتابل_كلينوب` | `fastapi_injectable.pytest_plugin.injectable_cleanup` | دالة |
| `فاستابي_ينجيكتابل_تسجيل_ريسيت_لوجير_هاندليرس` | `fastapi_injectable.logging.reset_logger_handlers` | دالة |
| `فاستابي_ينجيكتابل_تسجيل_كونفيجور_تسجيل` | `fastapi_injectable.logging.configure_logging` | دالة |
| `فاستابي_ينجيكتابل_ذاكرة_مؤقتة_ديبيندينسي_ذاكرة_مؤقتة` | `fastapi_injectable.cache.DependencyCache` | دالة |
| `فاستابي_ينجيكتابل_ذاكرة_مؤقتة_ديبيندينسي_ذاكرة_مؤقتة_امسح` | `fastapi_injectable.cache.DependencyCache.clear` | دالة |
| `فاستابي_ينجيكتابل_ذاكرة_مؤقتة_ديبيندينسي_ذاكرة_مؤقتة_جلب` | `fastapi_injectable.cache.DependencyCache.get` | دالة |
| `فاستابي_ينجيكتابل_سكوب_ينجيكتابل_سكوب` | `fastapi_injectable.scope.InjectableScope` | دالة |
| `فاستابي_ينجيكتابل_سكوب_ينجيكتابل_سكوب_2` | `fastapi_injectable.scope.injectable_scope` | دالة |
| `فاستابي_ينجيكتابل_سكوب_ينجيكتابل_سكوب_جلب_ذاكرة_مؤقتة` | `fastapi_injectable.scope.InjectableScope.get_cache` | دالة |
| `فاستابي_ينجيكتابل_كونكورينسي_شغّل_كوراوتين_تزامن` | `fastapi_injectable.concurrency.run_coroutine_sync` | دالة |
| `فاستابي_ينجيكتابل_كونكورينسي_لوب_ماناجير` | `fastapi_injectable.concurrency.LoopManager` | دالة |
| `فاستابي_ينجيكتابل_كونكورينسي_لوب_ماناجير_جلب_لوب` | `fastapi_injectable.concurrency.LoopManager.get_loop` | دالة |
| `فاستابي_ينجيكتابل_كونكورينسي_لوب_ماناجير_شغّل_ين_لوب` | `fastapi_injectable.concurrency.LoopManager.run_in_loop` | دالة |
| `فاستابي_ينجيكتابل_كونكورينسي_لوب_ماناجير_شوتدون` | `fastapi_injectable.concurrency.LoopManager.shutdown` | دالة |
| `فاستابي_ينجيكتابل_كونكورينسي_لوب_ماناجير_ضبط_لوب_ستراتيجي` | `fastapi_injectable.concurrency.LoopManager.set_loop_strategy` | دالة |
| `فاستابي_ينجيكتابل_كونكورينسي_لوب_ماناجير_ين_لوب` | `fastapi_injectable.concurrency.LoopManager.in_loop` | دالة |
| `فاستابي_ينجيكتابل_مزخرف_ضبط_وريجينال_فونك` | `fastapi_injectable.decorator.set_original_func` | دالة |
| `فاستابي_ينجيكتابل_مزخرف_ينجيكتابل` | `fastapi_injectable.decorator.injectable` | دالة |
| `فاستابي_ينجيكتابل_مين_ريجيستير_اب` | `fastapi_injectable.main.register_app` | دالة |
| `فاستابي_ينجيكتابل_مين_ريسولف_ديبيندينسيس` | `fastapi_injectable.main.resolve_dependencies` | دالة |
| `فاستابي_ينجيكتابل_وتيل_اسينك_جلب_ينجيكتيد_وبج` | `fastapi_injectable.util.async_get_injected_obj` | دالة |
| `فاستابي_ينجيكتابل_وتيل_امسح_ديبيندينسي_ذاكرة_مؤقتة` | `fastapi_injectable.util.clear_dependency_cache` | دالة |
| `فاستابي_ينجيكتابل_وتيل_جلب_ينجيكتيد_وبج` | `fastapi_injectable.util.get_injected_obj` | دالة |
| `فاستابي_ينجيكتابل_وتيل_سيتوب_جراسيفول_شوتدون` | `fastapi_injectable.util.setup_graceful_shutdown` | دالة |
| `فاستابي_ينجيكتابل_وتيل_كلينوب_كل_يكسيت_ستاكس` | `fastapi_injectable.util.cleanup_all_exit_stacks` | دالة |
| `فاستابي_ينجيكتابل_وتيل_كلينوب_يكسيت_ستاك_من_فونك` | `fastapi_injectable.util.cleanup_exit_stack_of_func` | دالة |
| `فاستابي_ينجيكتابل_سكوب_TYPE_تشيكينج` | `fastapi_injectable.scope.TYPE_CHECKING` | ثابت |
| `فاستابي_ينجيكتابل_مزخرف_TYPE_تشيكينج` | `fastapi_injectable.decorator.TYPE_CHECKING` | ثابت |
