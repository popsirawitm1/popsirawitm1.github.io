"""Reply to "ภาษี" comments on the Page's recent posts/Reels with the tax-checklist image.

Stands in for Meta's comment-to-message automation, which skips our API-uploaded Reels.
Stateless: a comment the Page already answered is skipped. Run by .github/workflows/tax-reply.yml.
Env: FB_PAGE_ID, FB_PAGE_TOKEN. DRY_RUN=1 lists targets without posting.
"""
import calendar, json, os, time, urllib.parse, urllib.request

G = "https://graph.facebook.com/v23.0"
PAGE, TOKEN = os.environ.get("FB_PAGE_ID"), os.environ.get("FB_PAGE_TOKEN")
DRY = os.environ.get("DRY_RUN") == "1"
KEYWORD = "ภาษี"
IMAGE = "https://popsirawitm1.github.io/tax-checklist/tax-checklist-2569.jpg"
REPLY = ("ป๊อบส่งเช็กลิสต์ยื่นภาษี ปี 2569 ให้แล้วครับ 🙌\n"
         "กดที่รูปค้างไว้ แล้วบันทึกเก็บไว้ได้เลย\n"
         "เช็กเงื่อนไขล่าสุดกับสรรพากร 1161 ก่อนยื่นนะครับ")
MAX_AGE = 7 * 86400  # only look at comments from the last 7 days


def api(path, data=None):
    q = {"access_token": TOKEN}
    if data is None:
        url = f"{G}/{path}{'&' if '?' in path else '?'}{urllib.parse.urlencode(q)}"
        return json.load(urllib.request.urlopen(url, timeout=30))
    body = urllib.parse.urlencode({**data, **q}).encode()
    return json.load(urllib.request.urlopen(f"{G}/{path}", body, timeout=30))


def wants_checklist(msg):
    # Short comment that is basically the keyword ("ภาษี", "ภาษีครับ", "ภาษี 🙏"); long questions get a human answer.
    core = "".join(ch for ch in (msg or "") if "\u0e00" <= ch <= "\u0e7f" or ch.isalnum())
    return KEYWORD in core and len(core) <= len(KEYWORD) + 8


def main():
    if not (PAGE and TOKEN):
        print("FB_PAGE_ID / FB_PAGE_TOKEN secrets not set yet; skipping")
        return
    now, done = time.time(), 0
    posts = api(f"{PAGE}/posts?fields=id,created_time&limit=30")["data"]
    for p in posts:
        comments = api(f"{p['id']}/comments?filter=stream&limit=100"
                       "&fields=id,message,created_time,from,comments.limit(50){from}")["data"]
        for c in comments:
            if c.get("from", {}).get("id") == PAGE or not wants_checklist(c.get("message")):
                continue
            t = calendar.timegm(time.strptime(c["created_time"][:19], "%Y-%m-%dT%H:%M:%S"))
            if now - t > MAX_AGE:
                continue
            if any(r.get("from", {}).get("id") == PAGE for r in c.get("comments", {}).get("data", [])):
                continue  # already answered by the Page
            print(("DRY " if DRY else "REPLY ") + c["id"], repr(c.get("message")))
            if not DRY:
                api(f"{c['id']}/comments", {"message": REPLY, "attachment_url": IMAGE})
                done += 1
    print("replied", done)


assert wants_checklist("ภาษี") and wants_checklist("ภาษี ครับ 🙏") and not wants_checklist("สอบถาม ภาษี ณ ที่จ่ายต้องยื่นไหม")

if __name__ == "__main__":
    main()
