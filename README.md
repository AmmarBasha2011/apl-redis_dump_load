# مكتبة redis_dump_load للغة APL

مكتبة redisdl للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `redisdl`.

## التثبيت

```
عمار مكتبة تحميل redis_dump_load
```

أو من داخل مشروعك:

```apl
استورد redisdl
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `redisdl`، فلازم تكون متسطبة:

```
pip install redis-dump-load
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 44، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريديسدل_إنشاء_لودير` | `redisdl.create_loader` | دالة |
| `ريديسدل_بايتات_اقرأ_غلاف` | `redisdl.BytesReadWrapper` | دالة |
| `ريديسدل_بايتات_اقرأ_غلاف_اقرأ` | `redisdl.BytesReadWrapper.read` | دالة |
| `ريديسدل_بايتات_اكتب_غلاف` | `redisdl.BytesWriteWrapper` | دالة |
| `ريديسدل_بايتات_اكتب_غلاف_اكتب` | `redisdl.BytesWriteWrapper.write` | دالة |
| `ريديسدل_جلب_يجسون` | `redisdl.get_ijson` | دالة |
| `ريديسدل_حمّل` | `redisdl.load` | دالة |
| `ريديسدل_حمّل_ستريمينج` | `redisdl.load_streaming` | دالة |
| `ريديسدل_حمّل_لومب` | `redisdl.load_lump` | دالة |
| `ريديسدل_دومبس` | `redisdl.dumps` | دالة |
| `ريديسدل_ريديس_غلاف` | `redisdl.RedisWrapper` | دالة |
| `ريديسدل_ريديس_غلاف_بتل_ور_مدة_حياة` | `redisdl.RedisWrapper.pttl_or_ttl` | دالة |
| `ريديسدل_ريديس_غلاف_بتل_ور_مدة_حياة_بيبيلين` | `redisdl.RedisWrapper.pttl_or_ttl_pipeline` | دالة |
| `ريديسدل_ريديس_غلاف_بيكسبير_ور_انتهاء` | `redisdl.RedisWrapper.pexpire_or_expire` | دالة |
| `ريديسدل_ريديس_غلاف_بيكسبير_ور_انتهاء_بيبيلين` | `redisdl.RedisWrapper.pexpire_or_expire_pipeline` | دالة |
| `ريديسدل_ريديس_غلاف_بيكسبيريت_ور_يكسبيريت` | `redisdl.RedisWrapper.pexpireat_or_expireat` | دالة |
| `ريديسدل_ريديس_غلاف_بيكسبيريت_ور_يكسبيريت_بيبيلين` | `redisdl.RedisWrapper.pexpireat_or_expireat_pipeline` | دالة |
| `ريديسدل_ريديس_غلاف_ديكود_بتل_ور_مدة_حياة_بيبيلين_قيمة` | `redisdl.RedisWrapper.decode_pttl_or_ttl_pipeline_value` | دالة |
| `ريديسدل_زسيت_ريدير` | `redisdl.ZsetReader` | دالة |
| `ريديسدل_زسيت_ريدير_سيند_كوماند` | `redisdl.ZsetReader.send_command` | دالة |
| `ريديسدل_زسيت_ريدير_هاندل_ريسبونس` | `redisdl.ZsetReader.handle_response` | دالة |
| `ريديسدل_ضبط_ريدير` | `redisdl.SetReader` | دالة |
| `ريديسدل_ضبط_ريدير_سيند_كوماند` | `redisdl.SetReader.send_command` | دالة |
| `ريديسدل_ضبط_ريدير_هاندل_ريسبونس` | `redisdl.SetReader.handle_response` | دالة |
| `ريديسدل_فرّغ` | `redisdl.dump` | دالة |
| `ريديسدل_قائمة_ريدير` | `redisdl.ListReader` | دالة |
| `ريديسدل_قائمة_ريدير_سيند_كوماند` | `redisdl.ListReader.send_command` | دالة |
| `ريديسدل_قائمة_ريدير_هاندل_ريسبونس` | `redisdl.ListReader.handle_response` | دالة |
| `ريديسدل_كلينت` | `redisdl.client` | دالة |
| `ريديسدل_كونكورينت_موديفيكاتيون_خطأ` | `redisdl.ConcurrentModificationError` | دالة |
| `ريديسدل_لودس` | `redisdl.loads` | دالة |
| `ريديسدل_مفتاح_ديليتيد_خطأ` | `redisdl.KeyDeletedError` | دالة |
| `ريديسدل_مفتاح_نوع_تشانجيد_خطأ` | `redisdl.KeyTypeChangedError` | دالة |
| `ريديسدل_مين` | `redisdl.main` | دالة |
| `ريديسدل_نص_اقرأ_غلاف` | `redisdl.TextReadWrapper` | دالة |
| `ريديسدل_نص_اقرأ_غلاف_اقرأ` | `redisdl.TextReadWrapper.read` | دالة |
| `ريديسدل_نص_ريدير` | `redisdl.StringReader` | دالة |
| `ريديسدل_نص_ريدير_سيند_كوماند` | `redisdl.StringReader.send_command` | دالة |
| `ريديسدل_نص_ريدير_هاندل_ريسبونس` | `redisdl.StringReader.handle_response` | دالة |
| `ريديسدل_هاش_ريدير` | `redisdl.HashReader` | دالة |
| `ريديسدل_هاش_ريدير_سيند_كوماند` | `redisdl.HashReader.send_command` | دالة |
| `ريديسدل_هاش_ريدير_هاندل_ريسبونس` | `redisdl.HashReader.handle_response` | دالة |
| `ريديسدل_ونكنون_نوع_خطأ` | `redisdl.UnknownTypeError` | دالة |
| `ريديسدل_يجسون_توب_ليفيل_عناصر` | `redisdl.ijson_top_level_items` | دالة |
