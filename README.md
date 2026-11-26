# Atlas Micro-Drama & Hybrid SaaS UI Video Editor (`atlas-microdrama-hyperframes`)

Bộ Skill **Đạo diễn & Kết xuất Video Ngắn 9:16 (`1080×1920 @ 24fps`)** theo phong cách viral **"Atlas: AI Store Builder"** — kết hợp **3D Pixar Micro-Drama (cắt đan xen Shot / Reverse-Shot từ 6 clip AI gốc)** + **Giao diện Hybrid SaaS UI Screencast** + **Màn hình chia đôi 50/50 Split-Screen** + **Dead-Center Glow Captions** + **Chuỗi thông báo nổ đơn Shopify** + **Bộ âm thanh SFX/BGM 48kHz tự động ducking** bằng **HyperFrames + GSAP + faster-whisper**.

---

## 1. Tính Năng Cốt Lõi

1. **Tự động chuẩn hóa & Bóc tách Word-Level Timestamps (`scripts/prep_and_transcribe.py`):**
   - Chuẩn hóa mọi tên file lộn xộn trong thư mục nguồn (`'4 .mp4'`, `'6'` thiếu đuôi...) về `1.mp4` .. `6.mp4`.
   - Bóc tách mốc thời gian từng từ bằng `faster-whisper` (`base.en`, `int8`) để tìm chính xác ranh giới cắt giữa 2 vế thoại trong cùng 1 clip Veo (`[0–3.5s]` và `[3.5–7.0s]`).
2. **Cấu trúc 5 Hồi · 12 Cảnh Đan Xen (Shot / Reverse-Shot Intercutting):**
   - Từ đúng **6 clip 3D AI gốc**, cắt đan xen bằng `data-media-start` và `data-duration` thành **12 cảnh phim liên hoàn** (`1a → 3a → 2a → 3b → 1b → 4a → 4b → [100% UI Screencast] → [50/50 Split-Screen + 2b] → 5 (+ Shopify Popups) → 6 (+ Revenue Proof) → End-Card CTA`).
3. **8 Lớp Giao Diện Hybrid SaaS UI (100% Vector / HTML5 / CSS3 — 0% Chữ Rác AI):**
   - Thẻ cảnh báo đỏ trên đỉnh (`#ui-hold-alert`, `#ui-restricted-alert`).
   - Thẻ phát hiện giải pháp OPA Enterprise Hub (`#ui-opa-discovery`) tích hợp sẵn vector linh vật Bò OPA (`#1B6EF3` / `#4DC4FF`).
   - Cảnh **100% Real UI Screencast** (`#ui-screencast-full`): 3 bước cấu hình tự động trượt ngang bật xanh (`power2.out`) + nút Publish.
   - Cảnh **50/50 Split-Screen** (`#ui-split-bottom`): Nửa trên cận mặt nhân vật phản chiếu ánh sáng xanh qua mắt kính, nửa dưới bảng Ads Manager bật xanh `ACTIVE`.
   - Chuỗi **3 Thẻ Nổ Đơn Shopify** (`#ui-shopify-popups`), thẻ **Revenue Proof** (`#ui-morning-proof`) và màn hình chốt **End-Card CTA** (`#ui-cta-endcard`).
4. **Dead-Center Glow Captions Chuẩn Atlas:**
   - 1–3 từ `ALL CAPS` đặt chính giữa khung hình với hào quang `text-shadow` kép và tô màu ngữ nghĩa (`.hl-red`, `.hl-green`, `.hl-blue`) kèm các thẻ hành động nghiêng (`*2:00 AM*`, `*GASP*`, `*HEAVY SIGH*`).
5. **Động Cơ Âm Thanh 48kHz & Làm Sạch Metadata (`scripts/synth_atlas_sfx.py` & `scripts/render_and_strip.sh`):**
   - Đính kèm sẵn 5 file âm thanh WAV 48kHz (`chime.wav`, `alert.wav`, `click.wav`, `whoosh.wav`, `bgm.wav` có `data-automation` ducking dưới lời thoại) và bộ font `Inter-*.ttf` local.

---

## 2. Cấu Trúc Thư Mục

```text
atlas-microdrama-hyperframes/
├── SKILL.md                                           # Tài liệu hướng dẫn chi tiết cho AI Agent
├── README.md                                          # Tổng quan kiến trúc & hướng dẫn cài đặt
├── install.sh                                         # Cài đặt symlink vào ~/.gemini/config/skills & ~/.claude/skills
├── requirements.txt                                   # Thư viện Python cần thiết (faster-whisper, numpy, scipy)
├── assets/
│   ├── audio/                                         # Bộ 5 file SFX & BGM 48kHz WAV chuẩn phòng thu
│   │   ├── alert.wav
│   │   ├── bgm.wav
│   │   ├── chime.wav
│   │   ├── click.wav
│   │   └── whoosh.wav
│   └── fonts/                                         # Bộ font Inter TTF local (vượt cổng hyperframes lint)
│       ├── Inter-Regular.ttf
│       ├── Inter-Medium.ttf
│       ├── Inter-SemiBold.ttf
│       └── Inter-Bold.ttf
├── references/
│   └── OPA_10_ATLAS_STYLE_SCRIPTS_AND_PROMPTS.md      # Toàn văn 10 kịch bản & 70 prompt 3D Pixar chuẩn form Atlas
├── scripts/
│   ├── prep_and_transcribe.py                         # Chuẩn hóa 6 clip & chạy faster-whisper word timestamps
│   ├── synth_atlas_sfx.py                             # Tổng hợp âm thanh SFX & BGM 48kHz bằng NumPy/SciPy
│   └── render_and_strip.sh                            # Lint, render 1080x1920 @ 24fps và xoá sạch metadata
└── templates/
    └── atlas-composition-template.html                # Template HyperFrames 12 cảnh + Hybrid UI + Glow Captions
```

---

## 3. Cài Đặt & Sử Dụng Nhanh

```bash
# 1. Cài đặt skill vào hệ thống Agent
bash ./install.sh

# 2. Chuẩn hóa thư mục 6 clip gốc & bóc tách word-level timestamps
python3 ./scripts/prep_and_transcribe.py "/duong/dan/kb_1" "/duong/dan/opa-atlas-kb1"

# 3. Kết xuất MP4 1080x1920 @ 24fps và xoá metadata
bash ./scripts/render_and_strip.sh \
  "/duong/dan/opa-atlas-kb1" \
  "/duong/dan/opa-atlas-kb1/opa_atlas_kb1_final.mp4"
```
