---
name: tiktok-script-vo
description: Tulis naskah video TikTok 15–60 detik (review skincare/fashion) lalu buat voice over edge-tts id-ID-GadisNeural dan subtitle .srt, siap dirender 9:16. Pakai saat user minta naskah, VO, atau subtitle video TikTok.
---
# Naskah + Voice Over + Subtitle

## Alur
1. Input: produk/topik, durasi target, gaya bahasa (santai, "kak/bestie").
2. Naskah dengan struktur:
   - HOOK (0–3 dtk): pertanyaan/masalah/hasil mengejutkan ("Kulit kusam padahal udah pakai 5 serum?")
   - ISI: 3 poin singkat, kalimat pendek ≤12 kata
   - BUKTI: tekstur, swatch, before–after, try-on
   - CTA: "Cek keranjang kuning" / "Follow buat part 2"
   ±2,5 kata per detik. Sertakan caption + 3–5 hashtag.
3. Voice over:
   `edge-tts --voice id-ID-GadisNeural --rate=+8% --text "..." --write-media vo.mp3 --write-subtitles vo.srt`
   (Windows: pakai Python env `C:\D\AI\tools\py-env\Scripts\python.exe -m edge_tts ...`)
4. Bakar subtitle & gabung ke klip 9:16 (ikuti SOP agen_editor bila tersedia):
   `ffmpeg -i klip.mp4 -i vo.mp3 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,subtitles=vo.srt:force_style='FontSize=14,Bold=1,Outline=2,Alignment=2,MarginV=120'" -map 0:v -map 1:a -shortest -c:v libx264 -c:a aac out.mp4`
5. Cek durasi dengan ffprobe dan laporkan path hasil.
