# AMAN Cyber City: Nouakchott 🛡️

**Cyber Escape Challenge — La Nuit de l'Info 2026 · Défi proposé par SupNum**

Serious game de cybersécurité : le groupe de pirates **« Sahel Noir »** veut paralyser Nouakchott en une nuit. Le joueur neutralise **5 attaques** de plus en plus difficiles, chacune en **4 étapes** (Apprendre · Détecter · Protéger · Comprendre), et récupère les fragments de la clé qui arrête l'attaque finale.

🇲🇷 العربية · 🇫🇷 Français · 🇬🇧 English — jouable sur ordinateur et mobile, sans serveur.

![Accueil](docs/screenshots/fr_02_home.png)

---

## 🇸🇦 بالعربية

لعبة جادة لتعلّم الأمن السيبراني. مجموعة القراصنة «الساحل الأسود» تهاجم نواكشوط، والهجمات **خمس** وكل واحدة أصعب من التي قبلها. تمر كل مهمة بـ **4 مراحل**: تعلّم، اكتشف، احمِ، افهم. مع كل مهمة يحصل اللاعب على جزء من مفتاح، والأجزاء مجتمعة توقف الهجوم الأخير.

| # | المكان | الهجوم | الصعوبة | الوقت | جزء المفتاح |
|---|---|---|---|---|---|
| 1 | المدرسة | التصيّد الاحتيالي (Phishing) | ★☆☆☆☆ | 4:00 | `SA` |
| 2 | البنك | القوة العمياء (Brute force) | ★★☆☆☆ | 4:00 | `HEL` |
| 3 | المستشفى | حقن SQL | ★★★☆☆ | 3:30 | `-4` |
| 4 | الاتصالات | حجب الخدمة (DDoS) | ★★★★☆ | 3:30 | `2` |
| 5 | محطة المياه | برنامج الفدية (Ransomware) | ★★★★★ | 5:00 | الرمز النهائي |

**كيف تزداد الصعوبة:**
- **عقوبة الخطأ:** تبدأ بخصم 10% من الأمان وتصل إلى 20%، مع خصم 20 ثانية في كل مرة.
- **التلميح:** مجاني في المهمة الأولى، ثم يكلّف 25 و50 و75 نقطة، ولا تلميح في المهمة الأخيرة.
- **نوع الإجابة:** تبدأ اختيارًا من متعدد، ثم تصير كتابة حرة (نطاق CIDR ورمز الإيقاف)، ثم فكّ ترميز من طبقتين.
- **الترابط:** المهمة الأخيرة لا تُحل دون أجزاء المفتاح التي جُمعت من المهام السابقة.


**تراث نواكشوط في اللعبة:**
- **مشهد الواجهة** مستوحى من المدينة: جامع بمئذنتين (الجامع السعودي)، ومنازل موريتانية، وزوارق ميناء الصيد الملوّنة، والمحيط الأطلسي، والكثبان، وخيمة وجمل.
- **خريطة واقعية تقريبية:** المحيط غربًا، والأحياء الحقيقية، والطرق الكبرى، والمطار، ووصول ماء آفطوط الساحلي.
- **8 بطاقات «هل تعلم؟»** موثّقة المصادر، وتُفتح بطاقة مع كل مهمة تنجزها.

![الخريطة بالعربية](docs/screenshots/ar_02_map.png)

---

## 🇫🇷 En français

### Les 5 missions × 4 étapes

| # | Lieu | Attaque | Apprendre | Détecter | Protéger | Comprendre |
|---|---|---|---|---|---|---|
| 1 | École | Phishing | Définition | Trouver le faux e-mail | Bonne réaction après un clic | Indice décisif |
| 2 | Banque | Force brute | Mot de passe le plus solide | IP de l'attaquant (journal) | Blocage + 2FA | Compte compromis |
| 3 | Hôpital | Injection SQL | Définition | Attaque dans le journal | Requêtes préparées | Données visées (NNI) |
| 4 | Télécoms | DDoS | Sens de « Distributed » | Pic de trafic | Saisir la plage CIDR | Pourquoi un botnet |
| 5 | Station d'eau | Ransomware | Définition | Processus `svch0st.exe` | Décoder Base64 + ROT13 et saisir le code final | Meilleure prévention |

**Règles :** chaque erreur coûte de la sécurité (10 → 20 %) et 20 s. La mission échoue à 50 % de sécurité ou à la fin du chrono. Le score dépend de la sécurité restante, du temps et des indices utilisés.


### 🏜️ Le patrimoine de Nouakchott dans le jeu

- **Scène d'accueil** inspirée de la ville : une mosquée à deux minarets (la Mosquée saoudienne), des maisons maures, les pirogues colorées du Port de pêche, l'Atlantique, les dunes, une khaïma et un dromadaire.
- **Carte réaliste (schématique)** : l'océan à l'ouest, les vrais quartiers (Tevragh-Zeina, Ksar, Capitale, Sebkha, El Mina, Arafat, Toujounine, Dar Naïm, Teyarett), les grands axes, l'aéroport Oumtounsy et l'eau d'Aftout Es-Saheli. Les 5 monuments marqués ◆ sont cliquables.
- **8 cartes « Le saviez-vous ? »** vérifiées, avec leurs sources dans [docs/SOURCES.md](docs/SOURCES.md). Elles apparaissent en carrousel sur l'accueil, dans chaque briefing et en récompense de chaque mission (album dans le profil).
- **Motif géométrique maure** (triangles et losanges) aux couleurs du drapeau.

### Conformité au défi « Cyber Escape Challenge »

- ✅ Section « Cyber Escape Challenge » intégrable dans l'application principale.
- ✅ Mission courte avec énigmes (20 au total, au-delà des 2–3 demandées).
- ✅ Saisie des réponses et vérification de la réussite.
- ✅ Lien avec le contexte de l'application hôte (`AMAN_CONFIG.hostName`).
- ✅ Bonus : graphismes SVG, animations, carte interactive.

![Étape Détecter](docs/screenshots/fr_06_detect.png)

---

## 🚀 Lancer / déployer

**En local :** ouvrir `index.html` dans un navigateur. Aucune installation n'est nécessaire.

**GitHub Pages :** le workflow `.github/workflows/pages.yml` publie le site automatiquement à chaque push sur `main`. Il faut l'activer une seule fois : *Settings → Pages → Source : GitHub Actions*.

### Intégrer dans l'application principale

1. Copier depuis `index.html` le bloc `<style>`, le bloc `<div id="aman-escape">` (entre `EMBED START` et `EMBED END`) et le dernier `<script>`.
2. Ajouter un lien **« Cyber Escape Challenge »** dans le menu principal de l'application.
3. Avant le `<script>`, déclarer le nom de l'application hôte :

```html
<script>
  window.AMAN_CONFIG = { hostName: { ar: "اسم تطبيقكم", fr: "Nom de votre app", en: "Your app name" } };
</script>
```

Tout le CSS est limité à `#aman-escape`, donc les styles de l'application hôte ne sont pas modifiés (c'est vérifié par les tests G01–G04).

---

## 🧪 Tests

95 tests de bout en bout tournent avec Playwright dans un vrai Chromium. Ils jouent le jeu comme un utilisateur.

```bash
pip install -r tests/requirements.txt
python -m playwright install --with-deps chromium
python tests/test_e2e.py           # ajouter --shots pour enregistrer des captures
```

| Groupe | Ce qui est vérifié |
|---|---|
| A | Traductions complètes AR/FR/EN, structure 5 × 4, difficulté croissante |
| B | Parcours complet en français, règles, score, indices, sauvegarde |
| C | Arabe (RTL), anglais, changement de langue en cours de partie |
| D | Échec (sécurité, chrono), réessayer |
| E | Sécurité (XSS) et données corrompues |
| F | Mobile 375 px (AR et FR) : aucun débordement, jeu complet |
| H | Patrimoine : cartes « Le saviez-vous ? », carte de la ville, monuments, album |
| G | Intégration dans une application hôte |

Les tests s'exécutent automatiquement sur GitHub à chaque push (`.github/workflows/tests.yml`).

---

## 🗂️ Structure

```
index.html                 le jeu complet (HTML + CSS + JS, autonome)
tests/test_e2e.py          tests de bout en bout (Playwright)
tests/requirements.txt
docs/SOLUTIONS.md          réponses (pour l'équipe et le jury)
docs/SOURCES.md            sources des faits sur le patrimoine
docs/REPORT.md             rapport technique et résultats des tests
docs/screenshots/          captures
.github/workflows/         CI (tests) + déploiement GitHub Pages
```

## 🛠️ Technique

- HTML, CSS et JavaScript vanilla, dans un seul fichier, sans framework ni build.
- Graphismes SVG/CSS faits main, sans aucune image externe.
- Polices Orbitron, Inter et Cairo via Google Fonts, avec repli système.
- Progression sauvegardée dans `localStorage` sur l'appareil, sans compte ni donnée personnelle.
- Accessibilité : navigation au clavier, `aria-live`, `prefers-reduced-motion`.

## 👥 Équipe

Équipe AMAN — La Nuit de l'Info 2026, site SupNum (Nouakchott).

Licence : [MIT](LICENSE).
