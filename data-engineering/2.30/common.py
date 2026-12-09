import os, platform, threading, http.server, functools

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
SITE = os.path.join(DATA, "site")

PAGES = {
    "index.html": """<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>متجر صغير</title></head>
<body><h1>متجر صغير</h1><p>ده موقع محلي بنشتغل عليه في الدرس.</p>
<ul>
<li><a href="products.html">المنتجات</a></li>
<li><a href="about.html">عن المتجر</a></li>
<li><a href="contact.html">اتصل بنا</a></li>
<li><a href="docs/">التوثيق</a></li>
<li><a href="robots.txt">robots.txt</a></li>
</ul></body></html>
""",
    "products.html": """<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>المنتجات</title></head>
<body><h1>المنتجات</h1>
<table><tr><th>المنتج</th><th>السعر</th><th>المخزون</th></tr>
<tr><td>شاي</td><td>65</td><td>37</td></tr>
<tr><td>بن</td><td>240</td><td>31</td></tr>
<tr><td>مكسرات</td><td>180</td><td>28</td></tr>
<tr><td>عصير</td><td>35</td><td>26</td></tr>
<tr><td>برطمان</td><td>90</td><td>24</td></tr>
<tr><td>لمبة مكتب</td><td>320</td><td>16</td></tr>
<tr><td>كابل USB-C</td><td>75</td><td>2</td></tr>
</table></body></html>
""",
    "about.html": """<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>عن المتجر</title></head>
<body><h1>عن المتجر</h1><p>متجر تجريبي، كل بياناته محلية.</p>
<p>مفيش إنترنت جوه الدرس، السيرفر بيشتغل على الجهاز نفسه.</p></body></html>
""",
    "contact.html": """<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>اتصل بنا</title></head>
<body><h1>اتصل بنا</h1>
<form method="post" action="/contact.html"><input name="name"><input name="email"><button>ابعت</button></form>
</body></html>
""",
    "docs/index.html": """<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>التوثيق</title></head>
<body><h1>التوثيق</h1><p>صفحة جوه فولدر، عشان نشوف إعادة التوجيه.</p>
<a href="../index.html">رجوع</a></body></html>
""",
    "robots.txt": "User-agent: *\nDisallow: /contact.html\n",
}


def versions():
    print("python %s" % platform.python_version())


def rule(title):
    print("== " + title)


def build_site():
    for name, html in PAGES.items():
        path = os.path.join(SITE, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
    return SITE


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass


def serve():
    build_site()
    handler = functools.partial(QuietHandler, directory=SITE)
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, "http://127.0.0.1:%d" % port
