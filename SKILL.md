---
name: atlas-microdrama-hyperframes
description: >-
  Biên tập và kết xuất video ngắn 9:16 (1080x1920, 24fps) theo phong cách viral
  "Atlas: AI Store Builder" (3D Pixar Micro-Drama + Hybrid SaaS UI Screencast +
  50/50 Split-Screen + Dead-Center Glow Captions + Cascading Shopify Order
  Notifications + Ducked Synth BGM & SFX) bằng HyperFrames + GSAP + faster-whisper
  từ bộ 6 clip 3D AI gốc (1.mp4 .. 6.mp4). Sử dụng khi người dùng yêu cầu dựng
  video từ thư mục 6 clip 3D chibi/Pixar (ví dụ kb 1 .. kb 10), dựng video theo
  phong cách Atlas Reel, hoặc đóng gói quảng cáo SaaS/Agency (như OPA Enterprise
  Agency Accounts) đan xen Shot/Reverse-Shot.
---

# Atlas Micro-Drama & Hybrid SaaS UI Video Editor (`atlas-microdrama-hyperframes`)

Skill này đóng gói toàn bộ quy trình biên tập tự động biến **6 clip 3D AI thô (`1.mp4` .. `6.mp4`)** thành một bộ phim ngắn quảng cáo SaaS/Agency `9:16` (`1080x1920`, `24fps`, `~46s–48s`) theo chuẩn viral **Atlas: AI Store Builder**.

---

## 1. Kiến Trúc Công Nghệ & Công Cụ Sử Dụng Trong Pipeline

Bản dựng không dùng phần mềm kéo thả thủ công mà được lập trình chính xác tới từng mili-giây bằng bộ 5 công cụ:
1. **HyperFrames Engine (`npx hyperframes` v0.9.84+) & GSAP 3.14:** Trình dựng video bằng HTML5/CSS3/SVG + GSAP seek-safe timeline, kết xuất qua Headless Chrome (`HYPERFRAMES_BROWSER_PATH=/usr/bin/google-chrome`) và FFmpeg (`CRF 16`, H.264 + AAC 48kHz Stereo).
2. **`faster-whisper` (`/home/thanh/.venvs/video-skills/bin/python`):** Bóc tách word-level timestamps từ 6 clip gốc để tìm chính xác điểm ngắt giữa 2 vế thoại trong cùng 1 clip Veo (`[0-3s]` và `[3-6s]`).
3. **OPA Design System (`opa-design-system-chatbot`):** Cung cấp vector linh vật Bò OPA (`#1B6EF3`, `#4DC4FF`), bảng màu Dark Glassmorphism (`#070B14`, `#0A1020`, `#00E676`, `#EF4444`) và bộ font `Inter` local (`assets/fonts/`).
4. **SciPy / NumPy Studio Audio Synthesizer (`scripts/synth_atlas_sfx.py`):** Tổng hợp bộ 5 âm thanh 48kHz WAV chuẩn phòng thu (`chime.wav` chuông nổ đơn Shopify kép B5→E6, `alert.wav` cảnh báo đỏ, `click.wav` click chuột UI, `whoosh.wav` chuyển cảnh, và `bgm.wav` nhạc nền Synth Pulse tự động ducking dưới lời thoại).
5. **Metadata Stripper (`strip-media-metadata`):** Xoá sạch thẻ `hyperframes_version`, `hyperframes_renderer` và C2PA/EXIF khỏi file MP4 trước khi bàn giao.

---

## 2. Quy Tắc Vàng Khi Cắt Đan Xen 6 Clip Gốc (Shot / Reverse-Shot)

Khi sinh bằng Google Flow / Veo theo phương pháp tối ưu credit, **6 clip gốc (`1.mp4` .. `6.mp4`) KHÔNG nằm theo thứ tự thời gian tuyến tính** mà mỗi clip `1`, `2`, `3`, `4` chứa 2 nhịp diễn độc lập (`[0–3.5s]` và `[3.5–7.0s]`).

Phải luôn dùng `data-media-start` và `data-duration` trên thẻ `<video>` của HyperFrames để đan xen thành **12 cảnh (Shots)** theo đúng cấu trúc 5 hồi sau:

| Hồi | Thứ tự Shot trên Timeline | Clip Nguồn & Vùng cắt (`data-media-start`) | Kỹ thuật Visual & Hybrid SaaS UI |
| :--- | :--- | :--- | :--- |
| **Hồi 1: Biến cố & Đối chất** | **Shot 1** (`0.0s – 2.2s`) | `1.mp4` (Nửa đầu `0.0s – 2.2s`) | Nhân vật chính đang ngồi máy tính lúc nửa đêm, nghe tiếng mở cửa/bước chân giật mình quay lại (`*2:00 AM*` ➔ `*GASP*`). |
| | **Shot 2** (`2.2s – 6.2s`) | `3.mp4` (Nửa đầu `0.0s – 4.0s`) | **Cut sang Co-founder/Sếp** giơ điện thoại chất vấn + **Top HUD Red Alert Card** (`#ui-hold-alert`) + SFX `alert.wav`. |
| | **Shot 3** (`6.2s – 10.2s`) | `2.mp4` (Nửa đầu `0.0s – 4.0s`) | **Reverse-Shot về Nhân vật chính** giơ tay thanh minh trước ánh sáng màn hình đỏ. |
| | **Shot 4** (`10.2s – 13.2s`) | `3.mp4` (Nửa sau `4.0s – 7.0s`) | **Reverse-Shot về Co-founder/Sếp** ra tối hậu thư (24h / 48h / trước giờ trưa). |
| **Hồi 2: Bế tắc & Phát hiện** | **Shot 5** (`13.2s – 15.9s`) | `1.mp4` (Nửa sau `3.5s – 6.2s`) | Nhân vật chính thở dài, ôm đầu bế tắc (`*HEAVY SIGH*`). |
| | **Shot 6** (`15.9s – 19.6s`) | `4.mp4` (Nửa đầu `0.0s – 3.7s`) | Góc quay sau lưng (OTS) nhìn màn hình báo lỗi đỏ + **Top HUD Red Restricted Card** (`#ui-restricted-alert`) + SFX `alert.wav`. |
| | **Shot 7** (`19.6s – 23.0s`) | `4.mp4` (Nửa sau `3.7s – 7.0s`) | Góc OTS màn hình chuyển sang giao diện xanh cobalt + **OPA Discovery Banner** (`#ui-opa-discovery`) + SFX `whoosh.wav`. |
| **Hồi 3: Screencast & Split 50/50** | **Shot 8** (`23.0s – 26.8s`) | **100% Real UI Screencast** (`#ui-screencast-full`) | Giao diện **OPA Cloud Console** toàn màn hình: 3 bước cấu hình tự động trượt ngang bật xanh (`power2.out`) + Nút CTA lớn + 3 tiếng `click.wav`. |
| | **Shot 9** (`26.8s – 29.5s`) | **Split-Screen 50/50:**<br>- Trên: `2.mp4` (Nửa sau `4.2s – 7.0s`)<br>- Dưới: `#ui-split-bottom` | **Nửa trên (`920px`):** Cận mặt nhân vật phản chiếu ánh sáng xanh lá qua mắt kính.<br>**Nửa dưới (`1000px`):** Bảng Ads Manager với 4 hàng công tắc bật xanh `ACTIVE`. Caption đặt ở `padding-top: 855px` ngay trên đường chia đôi. |
| **Hồi 4: Đêm nổ đơn** | **Shot 10** (`29.5s – 36.5s`) | `5.mp4` (`0.0s – 7.04s`) + **3 Thẻ Nổ Đơn Shopify** (`#ui-shopify-popups`) | 2 giây đầu hồi hộp nhìn điện thoại ➔ Từ giây thứ 2.2 trở đi ánh sáng xanh bùng lên kèm **3 thẻ thông báo Shopify** nảy liên hoàn khớp 3 tiếng chuông `chime.wav`. |
| **Hồi 5: Chứng minh & CTA** | **Shot 11** (`36.5s – 42.5s`) | `6.mp4` (`0.0s – 6.0s`) + **Revenue Proof Card** (`#ui-morning-proof`) | Sáng hôm sau: Co-founder/Sếp kinh ngạc nhìn kết quả trên màn hình + **Top Emerald Proof Banner** + `chime.wav`. |
| | **Shot 12** (`42.5s – 46.5s`) | **Atlas-Style End Card CTA** (`#ui-cta-endcard`) | Màn hình chốt thương hiệu OPA: Vòng hào quang linh vật Bò OPA + Tiêu đề lớn + 2 ô Metric Benchmark + Nút CTA `VISIT OPA.AGENCY · COMMENT "OPA"`. |

---

## 3. Quy Trình Thực Thi Từng Bước (Runbook)

### Bước 1: Chuẩn hóa thư mục Clip & Bóc tách Word-Level Timestamps
Chạy script [prep_and_transcribe.py](./scripts/prep_and_transcribe.py) để tự động chuẩn hóa tên file (kể cả các file bị đặt tên lỗi như `'4 .mp4'` hoặc `'6'` không có đuôi `.mp4`), chép bộ font `Inter` + bộ 5 file âm thanh `WAV` vào project, và xuất file `word_timestamps.json`:

```bash
/home/thanh/.venvs/video-skills/bin/python \
  ~/.gemini/config/skills/atlas-microdrama-hyperframes/scripts/prep_and_transcribe.py \
  "/duong/dan/thu/muc/kb_X" \
  "/duong/dan/workspace/opa-atlas-kbX"
```

> [!IMPORTANT]
> Nếu `6.mp4` bị sinh trùng cảnh với `5.mp4` (như trường hợp `kb 4`), hãy kiểm tra bằng `read_file` và cắt phần cuối của `6.mp4` (`data-media-start="2.0"`) nơi góc máy có màn hình dashboard xanh ở hậu cảnh để làm cảnh kết Hồi 5.

### Bước 2: Khởi tạo file `index.html` từ Template Chuẩn
Sao chép file mẫu [atlas-composition-template.html](./templates/atlas-composition-template.html) vào `/duong/dan/workspace/opa-atlas-kbX/index.html`, sau đó cập nhật:
1. **`data-media-start` & `data-duration` của 10 thẻ `<video>` (`#vid-shot-1` .. `#vid-shot-11`)** khớp với mốc giây trong `word_timestamps.json` của kịch bản đó.
2. **Nội dung các thẻ Hybrid SaaS UI** (`#ui-hold-alert`, `#ui-restricted-alert`, `#ui-opa-discovery`, `#ui-screencast-full`, `#ui-split-bottom`, `#ui-shopify-popups`, `#ui-morning-proof`, `#ui-cta-endcard`) bám sát nỗi đau và số liệu của kịch bản (tham khảo [OPA_10_ATLAS_STYLE_SCRIPTS_AND_PROMPTS.md](./references/OPA_10_ATLAS_STYLE_SCRIPTS_AND_PROMPTS.md)).
3. **Các thẻ Dead-Center Glow Captions (`#cap-01` .. `#cap-37`):**
   - Mỗi cụm từ chỉ dài **1–3 từ ALL CAPS**, đặt chính giữa màn hình (`.cap-layer`).
   - Dùng `<span class="hl-red">` cho con số thiệt hại/cảnh báo, `<span class="hl-green">` cho kết quả tích cực/doanh số/ROAS, và `<span class="hl-blue">` cho thương hiệu/tính năng OPA.
   - Trong cảnh Screencast toàn màn hình (Shot 8), thêm class `cap-screencast-pos` để đẩy caption xuống khoảng trống phía dưới cửa sổ UI.
   - Trong cảnh Split-Screen 50/50 (Shot 9), thêm class `cap-split-pos` để đặt caption ngay đường ranh giới `Y = 855px`.

### Bước 3: Lưu ý Bố Cục CSS Bắt Buộc Trong HyperFrames
- Trong HyperFrames, mọi phần tử có `class="clip"` đều mang `position: absolute; inset: 0` (cao full `1920px`).
- Vì vậy, container của các thẻ HUD trên đỉnh (`.hud-top-wrap`) và cột thông báo Shopify (`.notif-stack`) **BẮT BUỘC** dùng `flex-direction: column; align-items: center; justify-content: flex-start; padding-top: 84px`, và thẻ con bên trong phải có `height: auto; flex: 0 0 auto` để không bị kéo giãn dọc full màn hình.
- Không bao giờ dùng `@import` Google Fonts từ mạng; luôn dùng `@font-face` trỏ tới `assets/fonts/Inter-*.ttf` đã đi kèm trong skill để vượt qua kiểm tra `font_family_without_font_face` của `hyperframes lint`.

### Bước 4: Kiểm tra Snapshot, Kết xuất MP4 & Xoá Metadata
Chạy script [render_and_strip.sh](./scripts/render_and_strip.sh) để tự động chạy `hyperframes lint`, render video chất lượng cao (`--quality looks --fps 24`), chép bản sao về thư mục gốc của người dùng và xoá sạch metadata bằng `strip_metadata.py`:

```bash
~/.gemini/config/skills/atlas-microdrama-hyperframes/scripts/render_and_strip.sh \
  "/duong/dan/workspace/opa-atlas-kbX" \
  "/duong/dan/workspace/opa-atlas-kbX/opa_atlas_kbX_final.mp4" \
  "/duong/dan/thu/muc/kb_X/opa_atlas_kbX_final.mp4"
```
