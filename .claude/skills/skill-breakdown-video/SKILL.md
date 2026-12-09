---
name: skill-breakdown-video
description: Buat video pendek vertikal 9:16 (TikTok/Reels/Shorts) "Skill Breakdown" bergaya kartun 3D ala Pixar. Satu gerakan olahraga (mis. turnaround fade, crossover, tendangan, smash) dipecah jadi 3 langkah lewat slow-motion, badge "BREAKDOWN 1/3", lingkaran putus-putus, panah lime, dan label langkah. Pakai saat user minta video tutorial atau breakdown skill olahraga gaya animasi, atau menyebut video ala "ballbuddytv".
---

# Skill Breakdown Video (gaya kartun 3D)

## Hasil analisis video referensi (20 detik, 9:16, 30fps)
| Waktu | Bagian | Isi visual |
|---|---|---|
| 0–2 dtk | HOOK | Gerakan langsung terlihat penuh, dengan pil putih berisi judul "POST+TURN FADE" |
| 2–5 dtk | BREAKDOWN 1/3 | Slow-mo posisi awal (back down). Badge gelap di kiri atas dengan aksen lime dan 3 dash progres |
| 5–9 dtk | BREAKDOWN 2/3 | Freeze dan slow-mo. Lingkaran putus-putus di bola, elips lime di kaki pivot, panah putar, label "2 PIVOT & TURN" |
| 9–14 dtk | BREAKDOWN 3/3 | Lompat, fade ke belakang, release. Lingkaran di bola dan panah melengkung ke ring |
| 14–20 dtk | REPLAY | Diputar ulang kecepatan normal dari sudut lain, ditutup bola masuk ring (swish) sebagai payoff |

Gaya visualnya: karakter anak-anak 3D, gym hangat (dinding krem, matras teal, lantai kayu), kostum biru-kuning lawan putih, warna aksen **lime #BEFF28** plus putih di atas panel gelap. Teksnya sedikit, dan yang bercerita adalah visualnya.

## Modifikasi (supaya tidak menjiplak)
- Ganti olahraganya (futsal, badminton, voli, silat), karakternya (ciri lokal, jersey tim sendiri), dan arenanya (lapangan kampung, GOR).
- Tambahkan voice over bahasa Indonesia dengan edge-tts `id-ID-ArdiNeural`, 1 kalimat per langkah.
- Tambahkan CTA di akhir, misalnya "Coba 10x hari ini! Tag temanmu".
- Pakai nama, karakter, dan logo sendiri. Jangan pakai brand atau karakter milik orang lain.

## Alur kerja
1. **Pilih skill**: tentukan nama gerakan dan pecah jadi tepat 3 langkah, masing-masing 1–3 kata (contoh: BACK DOWN / PIVOT & TURN / FADE & RELEASE).
2. **Generate klip AI** (Veo/Kling/Runway/Hailuo, 9:16, 5–8 dtk per klip). Siapkan 2 klip: (a) gerakan utuh dari sudut samping, (b) replay dari sudut depan. Template prompt:
   > 3D animated Pixar-style short, a cheerful kid basketball player in a blue and yellow jersey #1 performs a [GERAKAN] against a defender in white jersey #23, warm indoor school gym, cream walls, teal padded wall mats, glossy wooden floor, soft golden lighting, side camera at waist height, smooth realistic motion, vertical 9:16, no text
   Jaga karakter tetap konsisten: pakai deskripsi yang sama persis atau image reference.
3. **Cari timestamp** tiap langkah dengan contact sheet:
   `ffmpeg -i clip.mp4 -vf "fps=4,scale=270:-1,tile=6x4" sheet.jpg`
4. **Isi spec JSON** (lihat `example_spec.json`). Koordinat memakai kanvas 1080x1920. Field per segmen:
   - `title` untuk hook, `step` untuk badge, `speed` (0.5 = slow-mo), `freeze` (detik)
   - `annotations`: `ring{at,r}`, `arrow{from,to,curve}`, `foot{at}`, `label{at,text}`
5. **Render**: `python scripts/render.py spec.json` (Windows: `C:\D\AI\tools\py-env\Scripts\python.exe`, set `FFMPEG=C:\D\AI\tools\ffmpeg.exe`).
6. **Audio**: isi `music` di spec, atau buat VO dulu:
   `edge-tts --voice id-ID-ArdiNeural --text "Langkah dua, pivot dan putar badan" --write-media vo2.mp3`
   lalu mix dengan ffmpeg (`amix`, musik -18dB).
7. **QC**: ambil 1 frame dari tiap segmen. Pastikan anotasi pas dengan bola atau kaki, teks tidak tertutup UI TikTok (aman di y 250–1550), dan durasi total 15–25 dtk.

## Aturan gaya
- Hook harus kurang dari 2 dtk dan langsung menampilkan gerakan terbaik.
- Satu langkah = satu fokus anotasi utama. Jangan menumpuk lebih dari 3 elemen.
- Slow-mo 0.5x saat breakdown, kecepatan normal saat replay. Akhiri dengan payoff (gol, poin, atau swish).
