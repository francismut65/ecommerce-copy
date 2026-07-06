import urllib.request as u
try:
    r = u.urlopen("http://127.0.0.1:5000/api/products", timeout=5)
    print("STATUS", r.status)
    print(r.read(100).decode("utf-8","replace"))
except Exception as e:
    print("ERROR", e)
