# @mashhurkardiolog — Premium Stories qoidalari

**Maqsad:** O'zbekistondagi eng ishonchli premium kardiologiya shaxsiy brendi.
**Auditoriya:** 25–65 yosh. **Til:** o'zbekcha, kirill (kerak bo'lsa ruscha versiya).
**Vaqt:** har kuni 09:00 Asia/Tashkent.

## Navbat
Toq kun — premium statik rasm/infografika (`premium.py`), juft kun — 15–30 s video.
Kuniga 1 konsepsiya, kerak bo'lsa 2–3 slayd. Fayllar: `kontent/YYYY-MM-DD/1.jpg|1.mp4, 2.jpg...` (tartib bilan joylanadi).

## Tibbiy qoidalar
ESC, AHA/ACC, WHO, NICE, Cochrane. Eng yangi tavsiya va yilini ko'rsat. To'qima yo'q.
Dori dozasi yo'q, Story orqali tashxis yo'q, qo'rqitish va kafolat yo'q. Manba slayd pastida.

## Dizayn
1080×1920. To'q ko'k, oq, grafit, oltin aksent. Montserrat (sarlavha) + Inter (matn).
Har slaydda: sarlavha · asosiy vizual · 2–4 fakt · xulosa · CTA.

## Video
0–3 s hook · 3–10 s muammo · 10–20 s ilmiy yechim · oxiri CTA. Subtitr har doim.

## Mavzular (takrorlanmasin — `joylangan.txt` ga qara)
Gipertoniya · infarkt belgilari · insult · xolesterin/ateroskleroz · taxikardiya · aritmiya ·
yurak yetishmovchiligi · diabet · semizlik · ovqatlanish · tuz · faollik · uyqu/stress ·
chekish · tekshiruvlar · EKG/ExoKG/Xolter · afsonalar · yangi tadqiqotlar · bemor xatolari.

## Yangilanish (28.11.2026) — Production System v2
1. **Web tekshiruv majburiy:** har mavzu WebSearch bilan ESC/AHA/ACC/WHO/NICE/Cochrane/PubMed'da tekshiriladi; havola, yil, eski↔yangi farq `konsepsiya.md` ga yoziladi. Tekshirib bo'lmasa — ochiq aytiladi.
2. **Ikki til:** UZ (kirill) — `kontent/<sana>/1.jpg|1.mp4`; RU — `kontent/<sana>/ru/`. Tarjima so'zma-so'z emas.
3. **Ovoz:** ElevenLabs, ovoz Farruh `9TwIsobDB8LwfbmaVTlt`, model eleven_v4, generations_count=1. mp3 → `audio/`. Video: `video.py <spec>.json`. Subtitr SRT ham saqlanadi (CapCut uchun).
4. **Stiker:** har kun `stiker.md` (опрос/quiz/savol/slider, UZ+RU) — API qo'ya olmaydi, qo'lda qo'shiladi.
5. **Haftalik tahlil:** har dushanba Windsor orqali story ko'rishlar/javoblar, eng yaxshi mavzular → `tahlil/<sana>.md`.

## Hafta navbati (28.11.2026 dan)
Dushanba — rasm · Seshanba — video · Chorshanba — rasm · Payshanba — video · Juma — rasm · Shanba — video · Yakshanba — rasm.
Har kuni UZ, keyin RU joylanadi. Tibbiy fakt web orqali tasdiqlanmasa — o'sha kontent JOYLANMAYDI, egaga sababi yoziladi.
