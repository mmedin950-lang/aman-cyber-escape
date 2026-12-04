# Solutions — مفتاح الإجابات

> Pour l'équipe et le jury. · للفريق ولجنة التحكيم.

| Mission | 1. Apprendre · تعلّم | 2. Détecter · اكتشف | 3. Protéger · احمِ | 4. Comprendre · افهم |
|---|---|---|---|---|
| 1 · École · المدرسة | Faux message qui imite une source de confiance | E-mail de `bourses@ecole-nkc-mr.net` | Changer le mot de passe + prévenir l'informatique | Le domaine `ecole-nkc-mr.net` imite `ecole-nkc.mr` |
| 2 · Banque · البنك | `Chameau-Dune-Thé-Vert-42` (phrase de passe longue) | `102.164.9.77` | Blocage après 5 échecs + 2FA | `caissier01` |
| 3 · Hôpital · المستشفى | Insère du code SQL pour manipuler la base | Injection SQL | Requêtes préparées (paramétrées) | Noms + NNI des patients |
| 4 · Télécoms · الاتصالات | Distributed | DDoS | `45.13.0.0/16` (aussi accepté : `45.13.*.*`, `45.13.*`, `45.13.0.0/255.255.0.0`) | L'attaque vient de milliers de machines (botnet) |
| 5 · Station d'eau · محطة المياه | Chiffre les fichiers et exige une rançon | `svch0st.exe` | Base64 → ROT13 → `KILL CODE = F1 + F2 + F3 + F4` → saisir **`SAHEL-42`** | Sauvegardes hors ligne + mises à jour |

**Fragments de clé · أجزاء المفتاح :** `SA` + `HEL` + `-4` + `2` = **`SAHEL-42`**

**Message chiffré (mission 5) :** `WFZZWSBQQlFSID0gUzEgKyBTMiArIFMzICsgUzQ=`
- Base64 → `XVYY PBQR = S1 + S2 + S3 + S4`
- ROT13 → `KILL CODE = F1 + F2 + F3 + F4`
