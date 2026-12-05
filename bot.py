import urllib.request
import urllib.error

url = "https://www.sahibinden.com/otomobil"

try:
    with urllib.request.urlopen(url, timeout=30) as response:
        html = response.read().decode("utf-8", errors="replace")
        print("HTTP durum:", response.status)
        print("Sayfa boyutu:", len(html))
        print("Sayfa baslangici:", html[:500])
except urllib.error.HTTPError as e:
    print("Erisim hatasi:", e.code)
    raise
except Exception as e:
    print("Baglanti hatasi:", str(e))
    raise
