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

## Rasmiy brend surati (28.11.2026 dan DOIMIY qoida)
Reference: `brand/ref1.jpg` (gorizontal, stetoskop qo'lda), `brand/ref2.jpg` (vertikal, qo'llar qovushgan).
**Vizual identifikatsiya:** yelkagacha to'g'ri qora soch, o'rtadan ajratilgan; to'q jigarrang ko'zlar; oq tibbiy xalat, qizil skrab, ko'k stetoskop; sadaf sirg'a va uzuk; xotirjam, ishonchli nigoh; zamonaviy klinika fonida.
**Qoidalar:**
- Har kunlik kontentda shifokor ishtirok etadi: rasm kunlari — 1-slaydda surat (`"photo"` maydoni, premium.py); video kunlari — hook va CTA sahnalarida surat (video.py, Ken Burns).
- Yuz FAQAT haqiqiy suratdan olinadi: kesish va kattalashtirishdan boshqa o'zgartirish yo'q (retush, AI-yuz, yuz almashtirish — taqiqlangan).
- Fondagi ko'k ventilyator kadrga tushmasin (crop).
- Bo'lmagan voqealarni (konferensiya, bemor qabuli va h.k.) AI bilan "suratga olingandek" yaratmaslik — bu obunachilarni chalg'itadi. Bunday sahnalar uchun haqiqiy suratlar so'raladi.
- AI ovoz shifokorniki deb ko'rsatilmaydi: video manba qatorida «Овоз: AI диктор» yoziladi; diktor — erkak ovozi (Farruh), shifokorning o'z ovozi bilan adashtirilmaydi.
- Yangi suratlar kelsa `brand/` ga qo'shiladi.

## AI obraz variantlari (vidIQ image_generate, reference: brand/ref1+ref2)
- Har safar yangi kiyim/poza/muhit — lekin yuz asl suratga mos bo'lishi SHART. Yaratilgan har bir rasm asl surat bilan solishtiriladi; yuz o'xshamasa — ishlatilmaydi (rad etilganlari repo'ga yuklanmaydi).
- Tasdiqlangan AI rasmlar: `brand/ai/` (egasi tasdiqlagandan keyin). Hozircha: 1_studiya_kostyum, 4_bej_studiya — egasining tasdig'ini kutmoqda.
- Bo'lmagan voqealar (konferensiyada nutq, mukofot va h.k.) yaratilmaydi. Neytral muhitlar: studiya, kabinet, klinika interyeri.
- Instagram qoidasi: fotorealistik AI rasm — «AI bilan yaratilgan» deb belgilanadi (story pastida kichik «AI визуал» yozuvi).
- Model: egasi **Nano Banana Pro** ni tanladi (28.11.2026) — yuz o'xshashligi eng yaxshi. Reference: ref1, ref2 (GitHub) + vidIQ kutubxonasidagi selfi imageId'lar: front 8db16a8d-eff2-4785-8c45-85ddbeb0427a, 45° 84a4f5db-f7be-49c5-b03d-8ab8fa3bd65f, profil c6b84846-a984-4c9a-a093-98d37a54c5b2 (selfilar ochiq repo'ga yuklanmaydi). Bir rasm ≈28 vidIQ krediti.
