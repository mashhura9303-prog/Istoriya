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

## YUZ QOIDASI (28.11.2026, egasining qat'iy talabi — avvalgi AI qoidalarini BEKOR QILADI)
- Shifokorning yuzi HECH QACHON AI bilan yaratilmaydi yoki qayta chizilmaydi (vidIQ/Nano Banana va boshqa image-generation — yuz uchun TAQIQLANGAN).
- Faqat original suratlar (`brand/ref*.jpg`, keyin `brand/retush/`) ishlatiladi.
- Ruxsat: yengil retush ≤10–15% (teri tonini tekislash, yaltirashni kamaytirish, yorug'lik/rang, tiniqlik). Yuz geometriyasi (shakl, ko'z, burun, lab, qosh, yosh) o'zgarmaydi.
- Fon almashtirish faqat compositing orqali: odam piksellari asl suratdan, faqat fon yangi.
- Kiyim/poza/rakurs xilma-xilligi — faqat YANGI HAQIQIY suratlar orqali (egasidan so'raladi).
- Tayyor rasmlar navbati (har kun boshqasi): brand/retush/ref1_r.jpg, ref2_r.jpg, ref1_navy.jpg, ref2_navy.jpg, ref2_bej.jpg, ref3_exokg_r.jpg (ExoKG xonasi, o'tirgan), ref5_maket_r.jpg (yurak maketi bilan). Yangi haqiqiy suratlar kelsa: `python3 retush.py retush` → `python3 retush.py fon ... navy|bej`.

## Diktor ovozlari (28.11.2026 dan)
- Ayol diktor: UZ — Dilzoda `dQR1p9Ft6NUixxE7xn1l`, RU — Elana `Qd4oZ0qGYYI8dkiby8he` (eleven_v4, generations_count=1). Video 30 s dan oshsa — atempo ≤1.2.
- Har doim «Овоз: AI диктор» belgisi. AI ovoz shifokorning GAPIRAYOTGAN haqiqiy videosiga HECH QACHON qo'yilmaydi (lab sinxroni — aldov bo'ladi). Haqiqiy video faqat o'z ovozi bilan.

## Formatlar (28.11.2026 dan) — KALENDAR.md ga qarang
- Hafta: Du rasm · Se video · Chor carousel(18:00)+e'lon story(09:00) · Pay video · Ju rasm · Sha carousel(18:00)+e'lon story · Yak savol-javob/interaktiv story.
- Carousel: 1080×1350, 5–8 slayd: 1 sarlavha+surat · 2 muammo · 3 ilmiy fakt · 4 sabab/xavf · 5 tavsiya · 6 xulosa · 7 CTA+surat · 8 manbalar. Fayllar: kontent/<sana>/carousel/1..N.jpg + caption.txt (UZ+RU bitta izohda). RU slaydlar: kontent/<sana>/ru/carousel/ (Feed'ga faqat UZ carousel chiqadi).
- Generator: karusel_build.py (namuna), premium.py "size":[1080,1350].
