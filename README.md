Last updated: 2026-12-08

# مكتبة ahk للغة APL

مكتبة ahk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ahk`.

## التثبيت

```
عمار مكتبة تحميل ahk
```

أو من داخل مشروعك:

```apl
استورد ahk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ahk`، فلازم تكون متسطبة:

```
pip install ahk
```

## الكلمات اللي بتضيفها

**78 عنصراً عربياً** (الدوال: 77، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اهك_ديريكتيفيس_أقصى_ثريدس` | `ahk.directives.MaxThreads` | دالة |
| `اهك_ديريكتيفيس_أقصى_ثريدس_بوفير` | `ahk.directives.MaxThreadsBuffer` | دالة |
| `اهك_ديريكتيفيس_أقصى_ثريدس_بير_هوتكي` | `ahk.directives.MaxThreadsPerHotkey` | دالة |
| `اهك_ديريكتيفيس_أقصى_ميم` | `ahk.directives.MaxMem` | دالة |
| `اهك_ديريكتيفيس_أقصى_هوتكيس_بير_ينتيرفال` | `ahk.directives.MaxHotkeysPerInterval` | دالة |
| `اهك_ديريكتيفيس_الو_سام_سطر_كومينتس` | `ahk.directives.AllowSameLineComments` | دالة |
| `اهك_ديريكتيفيس_تضمين` | `ahk.directives.Include` | دالة |
| `اهك_ديريكتيفيس_تضمين_اجين` | `ahk.directives.IncludeAgain` | دالة |
| `اهك_ديريكتيفيس_خطأ_ستد_اوت` | `ahk.directives.ErrorStdOut` | دالة |
| `اهك_ديريكتيفيس_ديريكتيف` | `ahk.directives.Directive` | دالة |
| `اهك_ديريكتيفيس_ديريكتيف_ميتا` | `ahk.directives.DirectiveMeta` | دالة |
| `اهك_ديريكتيفيس_كليبورد_مهلة` | `ahk.directives.ClipboardTimeout` | دالة |
| `اهك_ديريكتيفيس_مفتاح_هيستوري` | `ahk.directives.KeyHistory` | دالة |
| `اهك_ديريكتيفيس_مينو_ماسك_مفتاح` | `ahk.directives.MenuMaskKey` | دالة |
| `اهك_ديريكتيفيس_نو_تري_يكون` | `ahk.directives.NoTrayIcon` | دالة |
| `اهك_ديريكتيفيس_هوت_مفتاح_موديفير_مهلة` | `ahk.directives.HotKeyModifierTimeout` | دالة |
| `اهك_ديريكتيفيس_هوت_مفتاح_ينتيرفال` | `ahk.directives.HotKeyInterval` | دالة |
| `اهك_ديريكتيفيس_وارن` | `ahk.directives.Warn` | دالة |
| `اهك_ديريكتيفيس_وس_هوك` | `ahk.directives.UseHook` | دالة |
| `اهك_ديريكتيفيس_وين_فعّل_فورك` | `ahk.directives.WinActivateForce` | دالة |
| `اهك_ديريكتيفيس_ينبوت_ليفيل` | `ahk.directives.InputLevel` | دالة |
| `اهك_ديريكتيفيس_ينستال_كيبد_هوك` | `ahk.directives.InstallKeybdHook` | دالة |
| `اهك_ديريكتيفيس_ينستال_ماوس_هوك` | `ahk.directives.InstallMouseHook` | دالة |
| `اهك_مفاتيح_KEYS` | `ahk.keys.KEYS` | دالة |
| `اهك_مفاتيح_سترينجابل` | `ahk.keys.Stringable` | دالة |
| `اهك_مفاتيح_مفتاح` | `ahk.keys.Key` | دالة |
| `اهك_مفاتيح_مفتاح_كومبو` | `ahk.keys.KeyCombo` | دالة |
| `اهك_مفاتيح_مفتاح_موديفير` | `ahk.keys.KeyModifier` | دالة |
| `اهك_ميساج_B_64_بيناري_ريسبونس_ميساج` | `ahk.message.B64BinaryResponseMessage` | دالة |
| `اهك_ميساج_B_64_بيناري_ريسبونس_ميساج_ونباك` | `ahk.message.B64BinaryResponseMessage.unpack` | دالة |
| `اهك_ميساج_استثناء_ريسبونس_ميساج` | `ahk.message.ExceptionResponseMessage` | دالة |
| `اهك_ميساج_استثناء_ريسبونس_ميساج_ونباك` | `ahk.message.ExceptionResponseMessage.unpack` | دالة |
| `اهك_ميساج_اوت_من_ميساج_أنواع` | `ahk.message.OutOfMessageTypes` | دالة |
| `اهك_ميساج_بايتات_سطر_ريدابل` | `ahk.message.BytesLineReadable` | دالة |
| `اهك_ميساج_بايتات_سطر_ريدابل_ريدلين` | `ahk.message.BytesLineReadable.readline` | دالة |
| `اهك_ميساج_بوسيتيون_ريسبونس_ميساج` | `ahk.message.PositionResponseMessage` | دالة |
| `اهك_ميساج_بوسيتيون_ريسبونس_ميساج_ونباك` | `ahk.message.PositionResponseMessage.unpack` | دالة |
| `اهك_ميساج_بولين_ريسبونس_ميساج` | `ahk.message.BooleanResponseMessage` | دالة |
| `اهك_ميساج_بولين_ريسبونس_ميساج_ونباك` | `ahk.message.BooleanResponseMessage.unpack` | دالة |
| `اهك_ميساج_توم_جينيراتور` | `ahk.message.tom_generator` | دالة |
| `اهك_ميساج_ريسبونس_ميساج` | `ahk.message.ResponseMessage` | دالة |
| `اهك_ميساج_ريسبونس_ميساج_إلى_بايتات` | `ahk.message.ResponseMessage.to_bytes` | دالة |
| `اهك_ميساج_ريسبونس_ميساج_فروم_بايتات` | `ahk.message.ResponseMessage.from_bytes` | دالة |
| `اهك_ميساج_ريسبونس_ميساج_فقن` | `ahk.message.ResponseMessage.fqn` | دالة |
| `اهك_ميساج_ريسبونس_ميساج_ونباك` | `ahk.message.ResponseMessage.unpack` | دالة |
| `اهك_ميساج_ريكويست_ميساج` | `ahk.message.RequestMessage` | دالة |
| `اهك_ميساج_ريكويست_ميساج_فورمات` | `ahk.message.RequestMessage.format` | دالة |
| `اهك_ميساج_صف_ريسبونس_ميساج` | `ahk.message.TupleResponseMessage` | دالة |
| `اهك_ميساج_صف_ريسبونس_ميساج_ونباك` | `ahk.message.TupleResponseMessage.unpack` | دالة |
| `اهك_ميساج_عشري_ريسبونس_ميساج` | `ahk.message.FloatResponseMessage` | دالة |
| `اهك_ميساج_عشري_ريسبونس_ميساج_ونباك` | `ahk.message.FloatResponseMessage.unpack` | دالة |
| `اهك_ميساج_كوردينات_ريسبونس_ميساج` | `ahk.message.CoordinateResponseMessage` | دالة |
| `اهك_ميساج_كوردينات_ريسبونس_ميساج_ونباك` | `ahk.message.CoordinateResponseMessage.unpack` | دالة |
| `اهك_ميساج_مهلة_ريسبونس_ميساج` | `ahk.message.TimeoutResponseMessage` | دالة |
| `اهك_ميساج_نافذة_ريسبونس_ميساج` | `ahk.message.WindowResponseMessage` | دالة |
| `اهك_ميساج_نافذة_ريسبونس_ميساج_ونباك` | `ahk.message.WindowResponseMessage.unpack` | دالة |
| `اهك_ميساج_نافذة_قائمة_ريسبونس_ميساج` | `ahk.message.WindowListResponseMessage` | دالة |
| `اهك_ميساج_نافذة_قائمة_ريسبونس_ميساج_ونباك` | `ahk.message.WindowListResponseMessage.unpack` | دالة |
| `اهك_ميساج_نافذة_كونترول_قائمة_ريسبونس_ميساج` | `ahk.message.WindowControlListResponseMessage` | دالة |
| `اهك_ميساج_نافذة_كونترول_قائمة_ريسبونس_ميساج_ونباك` | `ahk.message.WindowControlListResponseMessage.unpack` | دالة |
| `اهك_ميساج_نص_ريسبونس_ميساج` | `ahk.message.StringResponseMessage` | دالة |
| `اهك_ميساج_نص_ريسبونس_ميساج_ونباك` | `ahk.message.StringResponseMessage.unpack` | دالة |
| `اهك_ميساج_نو_قيمة_ريسبونس_ميساج` | `ahk.message.NoValueResponseMessage` | دالة |
| `اهك_ميساج_نو_قيمة_ريسبونس_ميساج_ونباك` | `ahk.message.NoValueResponseMessage.unpack` | دالة |
| `اهك_ميساج_هل_نافذة_كونترول_قائمة_ريسبونس` | `ahk.message.is_window_control_list_response` | دالة |
| `اهك_ميساج_هل_وينجيت_ريسبونس_نوع` | `ahk.message.is_winget_response_type` | دالة |
| `اهك_ميساج_ينتيجير_ريسبونس_ميساج` | `ahk.message.IntegerResponseMessage` | دالة |
| `اهك_ميساج_ينتيجير_ريسبونس_ميساج_ونباك` | `ahk.message.IntegerResponseMessage.unpack` | دالة |
| `اهك_يكستينسيونس_يكستينسيون` | `ahk.extensions.Extension` | دالة |
| `اهك_يكستينسيونس_يكستينسيون_ريجيستير` | `ahk.extensions.Extension.register` | دالة |
| `اهك_يكستينسيونس_يكستينسيون_ريجيستير_ميثود` | `ahk.extensions.Extension.register_method` | دالة |
| `اهك_يكستينسيونس_يكستينسيون_ريجيستير_نافذة_ميثود` | `ahk.extensions.Extension.register_window_method` | دالة |
| `اهك_يكسيبتيونس_AHK_أساس_استثناء` | `ahk.exceptions.AHKBaseException` | دالة |
| `اهك_يكسيبتيونس_AHK_بروتوكول_خطأ` | `ahk.exceptions.AHKProtocolError` | دالة |
| `اهك_يكسيبتيونس_AHK_يكسيكوتيون_استثناء` | `ahk.exceptions.AHKExecutionException` | دالة |
| `اهك_يكسيبتيونس_اهك_يكسيكوتابل_نوت_فاوند_خطأ` | `ahk.exceptions.AhkExecutableNotFoundError` | دالة |
| `اهك_يكسيبتيونس_نافذة_نوت_فاوند_استثناء` | `ahk.exceptions.WindowNotFoundException` | دالة |
| `اهك_ميساج_TYPE_تشيكينج` | `ahk.message.TYPE_CHECKING` | ثابت |
