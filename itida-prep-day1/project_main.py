"""
يوم 1 — بلوك المشروع 6:30–8:00 بالليل: هيكل مشروع API + SQLite
النهاردة الهيكل والجلب والطباعة المنظمة بس — التخزين في SQLite يوم 2–3.

المشروع: طقس Open-Meteo (من غير مفتاح ولا تسجيل).
شغّله في PyCharm بعد: pip install requests
كمّل الـ TODOs بنفسك، وشغّل الملف بعد كل خطوة.

معيار نجاح الليلة:
1. البرنامج يجلب بيانات حقيقية ويطبع أول 6 ساعات منظمة (وقت — حرارة).
2. لو النت قطع أو الـ API رد بخطأ، يطبع رسالة واضحة وميقعش.
3. البيانات تتحول لقائمة dicts جاهزة تتخزن بكرة في SQLite من غير تعديل شكلها.
"""

import requests

URL = "https://api.open-meteo.com/v1/forecast"

# TODO 1: حط إحداثيات مدينتك (مثال القاهرة: 30.0444, 31.2357)
LAT = None
LON = None


def fetch_weather(lat, lon):
    """اجلب توقعات كل ساعة. ارجع البيانات عند النجاح، وNone عند أي خطأ.

    نفس نمط fetch_json بتاعة بلوك الصبح، بس هنا بنبعت params:
    TODO 2:
    1. params = {"latitude": lat, "longitude": lon,
                 "hourly": "temperature_2m", "timezone": "Africa/Cairo",
                 "forecast_days": 1}
    2. requests.get(URL, params=params, timeout=10)
    3. لو status_code مش 200: اطبع الكود وارجع None
    4. ارجع response.json()
    5. لفّ الكل في try/except requests.RequestException وارجع None
    """
    raise NotImplementedError("كمّل fetch_weather هنا")


def to_rows(data):
    """حوّل رد الـ API لقائمة dicts — ده الشكل اللي هيتخزن في SQLite بكرة.

    ملحوظة مهمة: hourly مش قائمة عناصر، دي قوائم متوازية:
        data["hourly"]["time"]           -> ["2026-12-16T00:00", ...]
        data["hourly"]["temperature_2m"] -> [14.2, ...]
    العنصر رقم i في القائمتين بتوع نفس الساعة.

    TODO 3: امشِ بـ zip على القائمتين وابنِ:
        [{"time": ..., "temperature": ...}, ...]
    وارجع القائمة.
    """
    raise NotImplementedError("كمّل to_rows هنا")


def main():
    if LAT is None or LON is None:
        print("حط LAT وLON بتوع مدينتك الأول (TODO 1)")
        return

    data = fetch_weather(LAT, LON)
    if data is None:
        print("الجلب فشل — شوف الرسالة اللي فوق")
        return

    rows = to_rows(data)

    # TODO 4: اطبع أول 6 صفوف منظمة، سطر لكل ساعة: الوقت — الحرارة°
    # TODO 5 (اختياري لو خلصت بدري): اطبع أعلى وأقل حرارة في اليوم
    #         من rows بس، من غير طلب جديد للـ API.
    print(f"وصل {len(rows)} صف — اطبع أول 6 (TODO 4)")


if __name__ == "__main__":
    main()
