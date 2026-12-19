"""
يوم 1 — تطبيق عملي: requests + JSONPlaceholder
بلوك 8:00–10:00

شغّله في PyCharm بعد: pip install requests
كمّل الـ TODOs بنفسك، وشغّل الملف بعد كل خطوة.
معيار النجاح: الحالات الثلاث تشتغل — نجاح، 404، وURL غلط — من غير ما البرنامج يقع.
"""

import requests

BASE = "https://jsonplaceholder.typicode.com"


def fetch_json(url):
    """اجلب JSON من URL. ارجع البيانات عند النجاح، وNone عند أي خطأ.

    TODO:
    1. requests.get(url, timeout=10)
    2. لو status_code == 404: اطبع رسالة وارجع None
    3. لو مش 200: اطبع الكود وارجع None
    4. ارجع response.json()
    5. لفّ الكل في try/except requests.RequestException وارجع None
    """
    raise NotImplementedError("كمّل fetch_json هنا")


def main():
    # 1) قائمة: اجلب /posts واطبع عنوان أول 3 بس
    posts = fetch_json(f"{BASE}/posts")
    if posts:
        for post in posts[:3]:
            print(post["id"], "-", post["title"])

    # 2) عنصر واحد: اجلب /posts/1 واطبع id وtitle بس، مش الرد كله
    # TODO

    # 3) رقم مش موجود: اجلب /posts/99999 — المفروض يرجع None بهدوء
    missing = fetch_json(f"{BASE}/posts/99999")
    print("missing ->", missing)

    # 4) POST: ابعت {"title": "test", "body": "hello", "userId": 1}
    #    لـ /posts بـ json=... واطبع status_code والرد (المفروض 201)
    # TODO

    # 5) URL غلط: جرّب fetch_json على دومين مش موجود
    #    المفروض يرجع None من الـ except، مش exception يوقف البرنامج
    # TODO


if __name__ == "__main__":
    main()
