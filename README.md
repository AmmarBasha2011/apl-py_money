Last updated: 2026-12-04

# مكتبة py_money للغة APL

مكتبة money للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `money`.

## التثبيت

```
عمار مكتبة تحميل py_money
```

أو من داخل مشروعك:

```apl
استورد money
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `money`، فلازم تكون متسطبة:

```
pip install py-money
```

## الكلمات اللي بتضيفها

**11 عنصراً عربياً** (الدوال: 10، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موني_كورينسي_كورينسي` | `money.currency.Currency` | دالة |
| `موني_كورينسي_كورينسي_هيلبير` | `money.currency.CurrencyHelper` | دالة |
| `موني_كورينسي_كورينسي_هيلبير_ديسيمال_بريسيسيون_فور_كورينسي` | `money.currency.CurrencyHelper.decimal_precision_for_currency` | دالة |
| `موني_كورينسي_كورينسي_هيلبير_سوب_ونيت_فور_كورينسي` | `money.currency.CurrencyHelper.sub_unit_for_currency` | دالة |
| `موني_موني_موني` | `money.money.Money` | دالة |
| `موني_موني_موني_فروم_سوب_ونيتس` | `money.money.Money.from_sub_units` | دالة |
| `موني_موني_موني_فورمات` | `money.money.Money.format` | دالة |
| `موني_يكسيبتيونس_كورينسي_ميسماتش_خطأ` | `money.exceptions.CurrencyMismatchError` | دالة |
| `موني_يكسيبتيونس_ينفاليد_اماونت_خطأ` | `money.exceptions.InvalidAmountError` | دالة |
| `موني_يكسيبتيونس_ينفاليد_وبيراند_خطأ` | `money.exceptions.InvalidOperandError` | دالة |
| `موني_موني_ROUND_HALF_UP` | `money.money.ROUND_HALF_UP` | ثابت |
