# Pop Studio — เว็บกลางรวมทุกช่อง

เว็บ static บน GitHub Pages (Jekyll ในตัว ไม่ใช้ GitHub Actions) ใช้เป็น

- หน้าแรก / Privacy Policy / Terms of Service ของ **Google Cloud OAuth consent screen** และ **YouTube API compliance audit**
- Privacy Policy URL / Terms URL / Data Deletion URL ของ **Meta (Facebook) App**
- หน้ารวมช่องให้คนดูกดไปแต่ละช่อง

เว็บจริง: **https://popsirawitm1.github.io/**

| หน้า | URL |
|---|---|
| หน้าแรก (Homepage) | https://popsirawitm1.github.io/ |
| Privacy Policy | https://popsirawitm1.github.io/privacy/ |
| Terms of Service | https://popsirawitm1.github.io/terms/ |
| Data Deletion (Meta) | https://popsirawitm1.github.io/data-deletion/ |
| โลโก้ 120×120 (Google) | https://popsirawitm1.github.io/logo.png |
| App icon 1024×1024 (Meta) | https://popsirawitm1.github.io/assets/logo-1024.png |
| Sitemap | https://popsirawitm1.github.io/sitemap.xml |
| หน้าช่อง | https://popsirawitm1.github.io/channels/&lt;slug&gt;/ |

---

## โครงสร้างไฟล์

```
_config.yml            ← ชื่อแบรนด์, เจ้าของ, อีเมล, วันที่นโยบาย (แก้ที่นี่ที่เดียว)
_data/channels.yml     ← ข้อมูลทุกช่อง (ชื่อ, หมวด, คำโปรย, ลิงก์, สี, โลโก้, disclaimer)
channels/<slug>.md     ← ไฟล์สั้น ๆ 1 ไฟล์ต่อ 1 ช่อง (สร้างหน้า /channels/<slug>/)
index.html             ← หน้าแรก
privacy.html           ← /privacy/
terms.html             ← /terms/
data-deletion.html     ← /data-deletion/
_layouts/              ← template (default = หน้ากลาง, channel = หน้าช่อง)
_includes/             ← head (meta/og), header, footer, ปุ่มลิงก์แพลตฟอร์ม
assets/css/style.css   ← สไตล์ทั้งหมด
assets/channels/       ← โลโก้แต่ละช่อง <slug>.png
logo.png               ← โลโก้แบรนด์รวม 120×120 (Google consent screen)
favicon.ico
sitemap.xml, robots.txt
_tools/make_images.py  ← สคริปต์สร้างโลโก้ตัวอักษร placeholder (ไม่ถูก publish)
```

เว็บนี้ไม่มี JavaScript, ไม่มี cookie, ไม่มี analytics, ไม่มีฟอร์ม

---

## ขั้นตอนทีละข้อ

### 1. Repo และ GitHub Pages

> repo `popsirawitm1/popsirawitm1.github.io` (Public) ถูกสร้างและ push แล้ว และเปิด Pages จาก branch `main` แล้ว
> ด้านล่างนี้เผื่อต้องทำใหม่/ตรวจสอบ

1. ไปที่ https://github.com/new → Repository name: `popsirawitm1.github.io` → เลือก **Public** → Create
2. push โค้ดนี้ขึ้น branch `main`
   ```bash
   git init -b main
   git add .
   git commit -m "Initial site"
   git remote add origin https://github.com/popsirawitm1/popsirawitm1.github.io.git
   git push -u origin main
   ```
3. ไปที่ repo → **Settings → Pages** → Build and deployment:
   Source = **Deploy from a branch**, Branch = **main** / **(root)** → Save
4. รอ 1–2 นาที (ดูสถานะที่แท็บ **Actions** หรือ Settings → Pages) แล้วเปิด https://popsirawitm1.github.io/
5. ติ๊ก **Enforce HTTPS** ในหน้า Settings → Pages (ปกติเปิดให้อัตโนมัติ)

### 2. Google Search Console (ยืนยันว่าเป็นเจ้าของโดเมน)

ต้องทำด้วย **บัญชี Google เดียวกับที่เป็น Owner/Editor ของโปรเจกต์ใน Google Cloud**

1. ไปที่ https://search.google.com/search-console → **Add property** → เลือกแบบ **URL prefix**
2. ใส่ `https://popsirawitm1.github.io/` (มี `/` ปิดท้าย)
3. เลือกวิธี **HTML file** → ดาวน์โหลดไฟล์ เช่น `google1a2b3c4d5e6f7g8h.html`
4. **วางไฟล์ไว้ที่ root ของ repo** — ระดับเดียวกับ `index.html`, `logo.png`, `_config.yml` (ห้ามใส่ในโฟลเดอร์ย่อย ห้ามเปลี่ยนชื่อ ห้ามแก้เนื้อหาในไฟล์)
   ```
   popsirawitm1.github.io/
   ├── google1a2b3c4d5e6f7g8h.html   ← วางตรงนี้
   ├── index.html
   ├── logo.png
   └── _config.yml
   ```
5. commit + push → รอ 1–2 นาที → เปิด `https://popsirawitm1.github.io/google1a2b3c4d5e6f7g8h.html` ให้เห็นข้อความในไฟล์ก่อน
6. กลับไป Search Console กด **Verify**
7. **ห้ามลบไฟล์นี้** หลังยืนยันแล้ว (Google ตรวจซ้ำเป็นระยะ)

> ทางเลือก: ถ้าเลือกวิธี **HTML tag** แทน ให้ก๊อปเฉพาะค่าใน `content="..."` ไปใส่ที่ `google_site_verification:` ใน `_config.yml` แล้ว push

### 3. Google Cloud → Google Auth Platform → Branding

https://console.cloud.google.com/auth/branding

| ช่อง | ใส่ค่า |
|---|---|
| App name | `Pop Studio` (ต้องตรงกับ `brand_name` ใน `_config.yml` ทุกตัวอักษร) |
| User support email | `popworks002@gmail.com` (ตรงกับ `contact_email`) |
| App logo | อัปโหลดไฟล์ `logo.png` (120×120) จาก repo นี้ |
| Application home page | `https://popsirawitm1.github.io/` |
| Application privacy policy link | `https://popsirawitm1.github.io/privacy/` |
| Application terms of service link | `https://popsirawitm1.github.io/terms/` |
| Authorized domains | `popsirawitm1.github.io` |
| Developer contact information | อีเมลของคุณ |

กด **Save** — ถ้า Authorized domain ขึ้นว่ายังไม่ได้ยืนยัน ให้กลับไปทำข้อ 2 ให้เสร็จก่อน (ต้องเป็นบัญชีเดียวกัน)

> หมายเหตุ: การอัปโหลดโลโก้จะทำให้ต้องผ่าน brand verification ด้วย ถ้าอยากให้เร็วขึ้น เว้นโลโก้ไว้ก่อนก็ได้

### 4. Audience → Publish app → ส่ง verification

https://console.cloud.google.com/auth/audience

1. Publishing status: **Testing** → กด **Publish app** → ยืนยัน → สถานะจะเป็น **In production**
2. ตั้งแต่ตอนนี้ refresh token ใหม่จะ**ไม่หมดอายุ 7 วัน**แล้ว แม้ verification ยังไม่ผ่าน
   (ระหว่างรอ ตอนล็อกอินจะเห็นหน้า "Google hasn't verified this app" → กด **Advanced** → **Go to Pop Studio (unsafe)** ได้ เพราะเป็นแอปของคุณเอง)
3. scope ที่ใช้ (`youtube.upload`, `youtube.force-ssl`, `youtube.readonly`) เป็น **sensitive scopes** → ไปที่ **Verification Center** กดส่ง verification
   - แอปที่ใช้เองคนเดียว (ไม่เกิน 100 ผู้ใช้) Google อนุญาตให้ใช้งานแบบ unverified ได้ แต่ถ้าอยากให้หน้าเตือนหายไป ให้ส่ง verification
4. สิ่งที่ Google มักขอ:
   - **Scope justification** (ภาษาอังกฤษ) ตัวอย่าง:
     - `youtube.upload` — *Used to upload videos and set thumbnails on my own YouTube channels.*
     - `youtube.force-ssl` — *Used to update titles, descriptions, tags and scheduled publish time of my own videos, and to post my own comment on my own videos. Narrower scopes do not support comment insertion.*
     - `youtube.readonly` — *Used to read my own channel information and video list to confirm upload and schedule status.*
   - **วิดีโอสาธิต** (อัปโหลด YouTube แบบ Unlisted, อังกฤษ): แสดงหน้า consent ที่มีชื่อ "Pop Studio" และ scope ครบ, แถบ URL ที่เห็น `client_id`, แล้วสาธิตการใช้งานจริงของแต่ละ scope (อัปโหลด, ตั้งเวลา, ใส่ปก, คอมเมนต์)
   - ตอบอีเมลจากทีม Trust & Safety ของ Google ให้ไว (เช็คใน inbox ของ User support / Developer contact email)

### 5. ขอ refresh token ใหม่ 1 ครั้ง (สำคัญ)

token ที่ได้มาตอนแอปยังเป็น **Testing** จะยังหมดอายุ 7 วันเหมือนเดิม แม้จะกด Publish แล้ว

1. เข้า https://security.google.com/settings/security/permissions → เลือก Pop Studio → **Remove access** (ล้างของเก่า)
2. รัน flow ล็อกอิน OAuth ในเครื่องมือของคุณใหม่ 1 รอบ → ได้ refresh token ใหม่
3. แทนที่ token เก่าในที่เก็บของคุณ — token ใหม่นี้จะไม่หมดอายุใน 7 วัน (หมดได้ถ้าคุณ revoke, เปลี่ยนรหัสผ่านบางกรณี, หรือไม่ได้ใช้ 6 เดือน)

### 6. Meta App → Settings → Basic → Live mode

https://developers.facebook.com/apps → เลือกแอป → **App settings → Basic**

| ช่อง | ใส่ค่า |
|---|---|
| Privacy Policy URL | `https://popsirawitm1.github.io/privacy/` |
| Terms of Service URL | `https://popsirawitm1.github.io/terms/` |
| User data deletion | เลือก **Data deletion instructions URL** → `https://popsirawitm1.github.io/data-deletion/` |
| App icon (1024×1024) | อัปโหลด `assets/logo-1024.png` |
| Category | เลือกที่ใกล้ที่สุด เช่น *Business and pages* |
| Contact email | `popworks002@gmail.com` |

กด **Save changes** → แล้วกด **Publish** / สลับ **App Mode** จาก Development เป็น **Live**

> ถ้าใส่ชื่อแอป Meta ที่ `meta_app_name` ใน `_config.yml` หน้า Privacy และ Data Deletion จะแสดงชื่อแอปให้ตรงกัน (แนะนำ)

### 7. วิธีเพิ่มช่องใหม่ในอนาคต

ตัวอย่าง: เพิ่มช่อง "ป๊อบกินอยู่" slug = `popeating`

**ขั้นที่ 1 — เพิ่มข้อมูล 1 ก้อนใน `_data/channels.yml`** (ก๊อปก้อนเดิมมาแก้ วางต่อท้ายไฟล์ ระวังการเว้นวรรคต้องตรงกัน)

```yaml
- slug: popeating
  name: "ป๊อบกินอยู่"
  name_en: "Pop Eating"
  category: "รีวิวร้านอาหาร"
  category_en: "Food reviews"
  tagline: "กินจริง จ่ายเอง"
  tagline_en: "Real food, paid by me"
  description: "คำอธิบายยาวในหน้าช่อง"
  colors:
    primary: "#FF7A59"
    secondary: "#B8325A"
    accent: "#FFE08A"
    accent_text: "#1F2A37"
  logo: "/assets/channels/popeating.png"
  links:
    youtube: "https://www.youtube.com/@popeating"
    facebook: ""
    tiktok: ""
    instagram: ""
  disclaimer: ""
  disclaimer_en: ""
```

**ขั้นที่ 2 — สร้างไฟล์ `channels/popeating.md`** มีแค่นี้:

```
---
layout: channel
slug: popeating
---
```

**ขั้นที่ 3 — ใส่โลโก้** ที่ `assets/channels/popeating.png` (สี่เหลี่ยมจัตุรัส แนะนำ 400×400 px)
ถ้ายังไม่มีรูป สร้าง placeholder อัตโนมัติได้:

```bash
pip install pillow
python _tools/make_images.py path/to/Kanit-Bold.ttf
```

(ฟอนต์: https://github.com/google/fonts/raw/main/ofl/kanit/Kanit-Bold.ttf — สคริปต์จะข้ามโลโก้ที่มีอยู่แล้ว)

**ขั้นที่ 4 — push**

```bash
git add .
git commit -m "Add channel popeating"
git push
```

รอ 1–2 นาที ช่องใหม่จะขึ้นที่หน้าแรก, มีหน้า `/channels/popeating/`, ถูกเพิ่มในรายชื่อช่องของ Privacy Policy และ sitemap อัตโนมัติ

> ช่องที่เพิ่มใหม่ถ้ามีเพจ Facebook ที่จะให้แอปโพสต์ ให้ใส่ลิงก์เพจใน `facebook:` ด้วย เพื่อให้ Privacy Policy ระบุเพจนั้นครบ
> ถ้าแก้เนื้อหา Privacy/Terms ให้แก้ `policy_date_th` / `policy_date_en` ใน `_config.yml` ด้วย

---

## Preview ในเครื่องก่อน push (ไม่บังคับ)

**แบบ Docker** (ไม่ต้องลง Ruby):

```bash
docker run --rm -it -p 4000:4000 -v "$PWD:/src" -w /src ruby:3.3 \
  bash -c "bundle install && bundle exec jekyll serve --host 0.0.0.0"
```

**แบบลง Ruby เอง**: ติดตั้ง Ruby+Devkit แล้ว `bundle install` → `bundle exec jekyll serve` → เปิด http://localhost:4000

---

## สิ่งที่ยังต้องกรอก

ค้นหาคำว่า `[` ในไฟล์เหล่านี้:

- `_config.yml` → `meta_app_name` (ชื่อแอปใน Meta)
- `_data/channels.yml`
  - เงินของป๊อบ: ลิงก์เพจ Facebook, TikTok, IG
  - ป๊อบทำงานอยู่: ลิงก์เพจ Facebook, TikTok, IG, ตรวจคำโปรยและสี (ตอนนี้เป็นร่าง)
  - ดำเล่า: หมวด, คำโปรย, ลิงก์ YouTube, เพจ Facebook, TikTok, IG, สี (ตอนนี้เป็นร่าง)
- โลโก้จริงของแต่ละช่อง → แทนที่ไฟล์ใน `assets/channels/`
- โลโก้แบรนด์จริง (ถ้ามี) → แทนที่ `logo.png` (120×120), `assets/logo-1024.png`, `favicon.ico`
- ไฟล์ยืนยัน Google Search Console `google[xxxx].html` → วางที่ root (ข้อ 2)

ช่องที่ลิงก์ยังว่าง `""` เว็บจะซ่อนปุ่มนั้นไว้เอง ไม่มีลิงก์เสีย
