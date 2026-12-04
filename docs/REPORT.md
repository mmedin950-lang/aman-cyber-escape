# تقرير المشروع — AMAN Cyber City: Nouakchott

**La Nuit de l'Info 2026 · تحدي Cyber Escape Challenge (SupNum)** · الإصدار 4

## 1. الخلاصة

- لعبة جادة في الأمن السيبراني بثلاث لغات: **العربية** (من اليمين إلى اليسار)، **والفرنسية**، **والإنجليزية**.
- **5 مهام × 4 مراحل = 20 لغزًا.** كل مهمة أصعب من التي قبلها.
- تعمل في ملف واحد `index.html`، بلا خادم وبلا مكتبات خارجية، على الحاسوب والجوال.
- **الاختبارات: 95/95 ناجحة**، ولا أخطاء JavaScript. شُغّلت في Chromium حقيقي عبر Playwright.
- واجهة مستوحاة من تراث نواكشوط الحقيقي، مع 8 بطاقات «هل تعلم؟» موثّقة المصادر.
- المستودع جاهز لـ GitHub: اختبارات آلية مع كل push، ونشر تلقائي على GitHub Pages.

## 2. السيناريو: عملية الساحل الأسود

تريد مجموعة القراصنة «الساحل الأسود» شلّ نواكشوط في ليلة واحدة. تبدأ بهدف سهل ثم تصعد نحو البنية الحيوية للمدينة. مع كل مهمة يحصل اللاعب على **جزء من مفتاح**:

`SA` + `HEL` + `-4` + `2` = **`SAHEL-42`**، وهو رمز إيقاف الهجوم الأخير.

## 3. بنية كل مهمة (4 مراحل)

| المرحلة | الهدف |
|---|---|
| 1. تعلّم (Apprendre) | بطاقة تشرح المفهوم، ثم سؤال للتحقق من الفهم |
| 2. اكتشف (Détecter) | تحليل دليل حقيقي: رسائل بريد، أو سجلات، أو رسم بياني، أو قائمة عمليات |
| 3. احمِ (Protéger) | اختيار الإجراء الصحيح أو كتابته |
| 4. افهم (Comprendre) | سؤال يربط ما حدث بالدرس |

## 4. المهام الخمس

| # | المكان | الهجوم | الصعوبة | الوقت | عقوبة الخطأ | التلميح |
|---|---|---|---|---|---|---|
| 1 | المدرسة | التصيّد الاحتيالي | ★ | 4:00 | ‎-10%‎ | مجاني |
| 2 | البنك | القوة العمياء | ★★ | 4:00 | ‎-10%‎ | ‎-25‎ نقطة |
| 3 | المستشفى | حقن SQL | ★★★ | 3:30 | ‎-15%‎ | ‎-50‎ نقطة |
| 4 | الاتصالات | حجب الخدمة DDoS | ★★★★ | 3:30 | ‎-15%‎ | ‎-75‎ نقطة |
| 5 | محطة المياه | برنامج الفدية | ★★★★★ | 5:00 | ‎-20%‎ | لا يوجد |

الإجابات كلها في `docs/SOLUTIONS.md`.

**القواعد:**
- كل خطأ يخصم 20 ثانية إضافة إلى نسبة الأمان.
- تفشل المهمة إذا نزل الأمان إلى 50% أو انتهى الوقت.
- **النقاط** = النقاط الأساسية + نسبة الأمان المتبقية + مكافأة الوقت (حتى 50) − تكلفة التلميحات.
- إعادة لعب مهمة لا تضاعف النقاط، ويُحفظ أفضل نتيجة فقط.

## 5. التقنية

- HTML وCSS وJavaScript عادية. التنسيقات محصورة في `#aman-escape` ليُدمج القسم في أي تطبيق دون أن يؤثر في تنسيقاته.
- **العربية:** واجهة من اليمين إلى اليسار (`dir="rtl"`) بخط Cairo. السجلات وعناوين IP وحقول الإدخال التقنية تبقى من اليسار إلى اليمين.
- **الحفظ:** `localStorage` على الجهاز، بلا حسابات ولا بيانات شخصية.
- **الأمان:** النصوص التي يدخلها اللاعب تُنظَّف من أكواد HTML قبل عرضها، وإذا كانت البيانات المحفوظة تالفة تعود اللعبة إلى شاشة الدخول دون توقف.

## 6. تراث نواكشوط في الواجهة

- **مشهد الواجهة:** نواكشوط عند الغروب. يظهر فيه جامع بمئذنتين مستوحى من الجامع السعودي، ومنازل موريتانية بأسطح مسنّنة، وزوارق ميناء الصيد الملوّنة على الرمل، والمحيط غربًا، والكثبان، وخيمة وجمل، والعلم الموريتاني.
- **الخريطة:** تقريبية لكنها على اتجاه المدينة الحقيقي، والمحيط فيها غربًا. عليها 9 أحياء حقيقية (تفرغ زينة، لكصر، العاصمة، لسبخة، الميناء، عرفات، توجنين، دار النعيم، تيارت)، وأربعة طرق كبرى (شارع جمال عبد الناصر، وطرق نواذيبو والأمل وروصو)، ومطار أم التونسي، وأنبوب آفطوط الساحلي من نهر السنغال، وحوض إديني.
- **المعالم:** 5 معالم يمكن النقر عليها: ميناء الصيد، والجامع السعودي، والمسجد المغربي، والمتحف الوطني، ولكصر التاريخي.
- **بطاقات «هل تعلم؟» الثماني:** تأسيس العاصمة، ولكصر، والجامع السعودي، والمسجد المغربي، وميناء الصيد، والمتحف الوطني والمخطوطات، والمدن القديمة في قائمة اليونسكو، وماء نهر السنغال. تظهر في ثلاثة أماكن:
  - على الصفحة الرئيسية، بالتناوب.
  - في بطاقة كل مهمة.
  - كمكافأة عند نجاح المهمة، وتُجمع في ألبوم داخل الملف الشخصي.
- **المصادر:** كل معلومة مأخوذة من مصدر موثّق، والقائمة في `docs/SOURCES.md` (اليونسكو، ويكيبيديا، Universalis، البنك الإفريقي للتنمية، وغيرها).
- **الزخرفة:** شريط هندسي من مثلثات ومعيّنات مستوحى من الزخارف الموريتانية، بألوان العلم والرمل.

## 7. نتائج الاختبارات (95/95)

| # | الاختبار | النتيجة |
|---|---|---|
| A01 | Every UI string exists in AR, FR and EN | ✅ |
| A02 | Every level text (story, questions, hints, options, lessons) exists in AR, FR and EN | ✅ |
| A03 | 5 levels × 4 phases (learn, detect, protect, understand) | ✅ |
| A04 | Levels 1–4 have a hint for every phase | ✅ |
| A05 | Key fragments assemble the final code SAHEL-42 | ✅ |
| A06 | Difficulty rises: stars 1→5, penalty 10→20, hint cost 0→none | ✅ |
| B01 | Page opens on the login screen | ✅ |
| B02 | Empty player name is refused | ✅ |
| B03 | Login with Enter → home, progress 0/5 | ✅ |
| B04 | Locked level 4 cannot be opened before level 1 | ✅ |
| B05 | City security starts at 50% | ✅ |
| B06 | Brief L1: 04:00, ★☆☆☆☆, free hints, 4 phases listed | ✅ |
| B07 | Phase 1 'Apprendre' shows the lesson card and phase bar 1/4 | ✅ |
| B08 | Submit without an answer → message, no penalty | ✅ |
| B09 | Wrong answer → -10% security, -20 s, message | ✅ |
| B10 | Hint is shown (free at level 1) | ✅ |
| B11 | Correct → phase 2 'Détecter' (2/4) | ✅ |
| B12 | Phase 3 'Protéger' reached | ✅ |
| B13 | Phase 4 'Comprendre' reached | ✅ |
| B14 | Level 1 complete after 4 phases → win, fragment SA | ✅ |
| B15 | Level 1 score = 100 + 90 security + time bonus (no hint cost) | ✅ |
| B16 | 'Mission suivante' opens level 2 (★★, hint -25) | ✅ |
| B17 | L2 Apprendre: long passphrase is the strongest | ✅ |
| B18 | L2 Détecter shows the brute-force log | ✅ |
| B19 | L2 Comprendre: wrong account rejected | ✅ |
| B20 | L2 complete, fragment HEL, hint cost 25 deducted | ✅ |
| B21 | L3 Protéger shows the vulnerable query | ✅ |
| B22 | L3 wrong fix costs 15% | ✅ |
| B23 | L3 complete (NNI understood), fragment -4 | ✅ |
| B24 | L4 Détecter shows the traffic spike chart | ✅ |
| B25 | L4 wrong CIDR 45.0.0.0/8 rejected, answer kept | ✅ |
| B26 | L4 CIDR 45.13.0.0/16 accepted (spaces, Enter key) | ✅ |
| B27 | L4 complete (botnet understood), fragment 2 | ✅ |
| B28 | After 4 levels: city security 95%, 4 fragments | ✅ |
| B29 | L5 brief: ★★★★★, 05:00, no hints | ✅ |
| B30 | L5 hint button refuses | ✅ |
| B31 | L5 wrong answer costs 20% | ✅ |
| B32 | Base64 then ROT13 reveals 'KILL CODE = F1 + F2 + F3 + F4' | ✅ |
| B33 | Invalid Base64 → error message, no crash | ✅ |
| B34 | Wrong final code rejected | ✅ |
| B35 | Final code (any case) → phase 4 | ✅ |
| B36 | Final screen 'Nouakchott est sauvée', 5/5, 5 lessons | ✅ |
| B37 | Total score = sum of level scores | ✅ |
| B38 | Map: 100% and 'sauvée' alert | ✅ |
| B39 | Replay does not double-count the score | ✅ |
| B40 | Leaderboard: player highlighted, sorted | ✅ |
| B41 | Profile: 3/3 achievements unlocked | ✅ |
| B42 | Progress persists after reload | ✅ |
| B43 | Reset clears progress | ✅ |
| C01 | Arabic switches the layout to RTL | ✅ |
| C02 | Arabic UI texts shown | ✅ |
| C03 | Arabic map labels | ✅ |
| C04 | Arabic brief with 4 phases | ✅ |
| C05 | Arabic phase bar and lesson card | ✅ |
| C06 | Arabic error message | ✅ |
| C07 | Arabic: level 1 completed | ✅ |
| C08 | Arabic: whole game (5 levels × 4 phases) playable | ✅ |
| C09 | Arabic player name shown safely in leaderboard | ✅ |
| C10 | Technical input stays left-to-right in Arabic | ✅ |
| C11 | Switching AR→FR mid-puzzle keeps answer and phase | ✅ |
| C12 | English UI works | ✅ |
| C13 | Alternative CIDR 45.13.*.* accepted | ✅ |
| C14 | Language choice persists after reload | ✅ |
| C15 | English: whole game playable | ✅ |
| D01 | L1 fails after 5 errors (security 50%) | ✅ |
| D02 | 'Voir l'explication' shows the lesson | ✅ |
| D03 | Retry restarts with full time, 100%, phase 1 | ✅ |
| D04 | Timer counts down (100 s → 02:20) | ✅ |
| D05 | Timer turns red under 30 s | ✅ |
| D06 | Time out → mission failed | ✅ |
| D07 | Timer stops after failure | ✅ |
| E01 | Player name is HTML-escaped (no XSS) | ✅ |
| E02 | Corrupted saved data → falls back to login, no crash | ✅ |
| E03 | Unknown saved language → falls back to French | ✅ |
| F-ar-1 | Mobile 375px (AR): no horizontal overflow on 34 screens | ✅ |
| F-ar-2 | Mobile (AR): whole game playable | ✅ |
| F-fr-1 | Mobile 375px (FR): no horizontal overflow on 34 screens | ✅ |
| F-fr-2 | Mobile (FR): whole game playable | ✅ |
| H01 | 8 heritage cards + map landmarks fully translated (AR/FR/EN) with sources | ✅ |
| H02 | Home shows a 'Le saviez-vous ?' heritage card (1/8) | ✅ |
| H03 | Carousel next/previous cycles through the facts | ✅ |
| H04 | Map shows the Atlantic, real districts, roads and water pipeline | ✅ |
| H05 | Map shows 5 clickable heritage landmarks | ✅ |
| H06 | Clicking the fishing-port landmark opens its heritage card | ✅ |
| H07 | Landmarks work with the keyboard (Enter) | ✅ |
| H08 | Mission brief shows its heritage card | ✅ |
| H09 | Winning a mission unlocks a heritage card | ✅ |
| H10 | Profile album: 2 of 5 cards unlocked, clicking one shows it | ✅ |
| H11 | Arabic: map districts and landmarks in Arabic | ✅ |
| H12 | Arabic heritage card ('هل تعلم؟') | ✅ |
| G01 | Embedded: host app name shown | ✅ |
| G02 | Embedded: host name translated in Arabic | ✅ |
| G03 | Embedded: host styles untouched & host page stays LTR | ✅ |
| G04 | Embedded: game fully playable inside host page | ✅ |
| Z01 | No JavaScript errors during the whole run | ✅ |

**خلل اكتشفته الاختبارات وأُصلح:** كان الضغط على Enter فوق معلم في الخريطة يسبّب خطأ JavaScript، لأن عناصر SVG لا تدعم `.click()`. صار الحدث يُرسل بطريقة صحيحة، والاختبار H07 يتحقق من ذلك.

## 8. القيود

- لوحة المتصدرين محلية على الجهاز، والمنافسون فيها نموذجيون. المشاركة بين الأجهزة تحتاج خادمًا.
- الحلول موجودة في كود الصفحة، وهذا لا مفرّ منه في لعبة تعمل دون خادم.
- ربط القصة بموضوع التطبيق الرئيسي يقتصر حاليًا على اسم التطبيق (`AMAN_CONFIG.hostName`).
- الخريطة تقريبية وليست بمقياس رسم، والمشهد رسم أصلي مستوحى من المدينة وليس نسخة مطابقة لأي مبنى.
