import requests, re, json, time, random

GALLERY_ID = "boobs"
BASE = "https://gall.dcinside.com/mgallery/board/lists/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "ko-KR,ko;q=0.9",
    "Referer": "https://www.dcinside.com/",
}

def fetch_nos():
    nos = set()
    for page in range(1, 6):
        url = f"{BASE}?id={GALLERY_ID}&page={page}"
        try:
            resp = requests.get(url, headers=HEADERS, timeout=10)
            resp.raise_for_status()
            for m in re.findall(r"no=(\d+)", resp.text):
                n = int(m)
                if 0 < n < 1000000:
                    nos.add(n)
            time.sleep(0.5)
        except Exception as e:
            print(f"[page {page}] 실패: {e}")
    nos = list(nos)
    random.shuffle(nos)
    return nos[:300]

if __name__ == "__main__":
    nos = fetch_nos()
    with open("public/posts.json", "w", encoding="utf-8") as f:
        json.dump({"updated": time.time(), "nos": nos}, f, ensure_ascii=False)
    print(f"[OK] {len(nos)}개 번호 저장")
