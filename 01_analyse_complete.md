# 01 — Analyse complète : Call It By Your Name (CIBYN)

*Dernière mise à jour : 11 juin 2026 — sources : call du 29/04 (Plaud, transcript intégral), mails de Flore, recherche publique.*

---

## 1. La marque

- **Call It By Your Name**, fondée en **2020** par **Colombe Campana** (20+ ans dans la mode).
  Concept : bandanas traditionnels sourcés en Caroline du Sud, upcyclés et **brodés main à Paris**
  → sacs (cabas, seaux, pochettes), accessoires, vêtements, bandanas en soie. Personnalisation broderie.
- Positionnement **premium accessible** : cabas ~200–215 $ chez Net-a-Porter, AOV site ~200 € (≈300 $ aux US).
- Distribution validée par le marché : **Net-a-Porter, Free People, Smallable, Otte NY, Beaureguards,
  collab Balzac Paris, Oh My Cream** + presse (Who What Wear, Grazia UK : « the buzzy French bag brand »).
- E-shop : **Shopify (plan Advanced, ~350 €/mois)** + **Global-e** (« Globally ») depuis **octobre 2025**
  pour l'international (devises, langues, douanes, taxes US, adresses Japon). Klarna à l'international,
  Alma en France (paiement fractionné) — **mais quasi invisibles sur le site**.
- Équipe e-shop : **Flore Campana** (e-commerce manager, revenue récemment — la personne qui l'avait
  remplacée a laissé GA4 à l'abandon), **Nicolas Portrait** (sujets techniques/persos), **Achille
  Cahen-Salvador**, Colombe (fondatrice), Hermine (Brandisory, conseil/finance — réunion DAF sur les
  marges et le stack d'apps). **Pas de dev en interne** — point de douleur explicite.

## 2. Les chiffres (énoncés au call, jan → 28 avril 2026 vs 2025)

### Funnel global
| Métrique | 2025 | 2026 YTD | Δ |
|---|---|---|---|
| Conversion visiteur → achat | **1,05 %** | **0,92 %** | −12 % |
| Visiteurs → atteinte checkout | ~3,3 % | ~3,3 % | stable |
| **Checkout atteint → paiement finalisé** | **34 %** | **28 %** | **−6 pts** |
| Volume checkout YTD | — | 26 540 atteints / 7 455 payés | — |

→ La déperdition est **concentrée dans le checkout**, pas en amont. Le trafic et l'add-to-cart tiennent.

### Par pays (checkout atteint → payé)
| Pays | 2025 | 2026 | Δ | Notes |
|---|---|---|---|---|
| US | 31 % | 27,5 % | −3,5 pts | 1er marché, via Global-e, livraison flat **35 $** |
| France | 39 % | 35 % | −4 pts | **sans Global-e** → la baisse est aussi domestique |
| UK | 39,3 % | 31,7 % | **−7,6 pts** | plus gros décrochage ; seuils retravaillés avec Global-e (« ça va mieux depuis ») |
| Japon | 23,1 % | 19,3 % | −3,8 pts | 3e marché (~6 % du CA brut), a doublé en volume |

### Business
- CA : **~3–3,5 M€ en 2025**, 2026 en forte croissance (« on est à 200 % » — ventes totales ;
  ventes nettes ~1,8–2 M€ sur la période regardée en séance, à recouper).
- Mars 2026 : **~900 k€** (+500 k€ vs objectif) dopé par les **−20 % anniversaire** (10 jours, rituel annuel).
  En promo, la conversion passe à **1,5–2 %+** selon pays.
- **Manque à gagner estimé : ~1 648 commandes YTD** si le checkout était resté à 34 %
  → **≈ 350–450 k€ de CA brut sur 4 mois**, soit **~1–1,3 M€ en rythme annuel**.
- Retours : ~3–4 % en régime normal (25 % du CA est personnalisé donc non retournable),
  10 % au Q1 2026 (effet retours étendus Black Friday/Noël tombés en janvier). Avril : 60 k€ / 900 k€.
- Trafic : **80 % mobile, dont 90 % iPhone**. Apple Pay et Shop Pay actifs (Shop Pay ajouté par
  Global-e après le lancement d'octobre).
- Global-e : **6–8 % du CA brut**, engagement **jusqu'à octobre 2026**. Support lent (tickets),
  CSM débordée mais de bonne volonté. A résolu de vrais problèmes (douane US, idéogrammes japonais).
- Seuils livraison gratuite : **US 450 $ pour un AOV de ~300 $ (1,5×)** ; avant Global-e : FR 250 €,
  worldwide 600 €. Les 35 $ US n'apparaissent **qu'au refresh du checkout après saisie de l'adresse**.
- Prix US : **+17 %** vs prix EUR. Concurrent direct (même segment) : **+30 %** avec seuil livraison
  agressif → top line bien meilleure. Jamais testé côté CIBYN (débat interne non tranché).
- Stack apps : non maîtrisé (« j'ai l'impression de rajouter des surcouches partout sans traiter la
  base »). Ligne **Joor ~11 k$** (plateforme wholesale B2B — paiements inclus), app fraude, apps
  inconnues en gris dans le tableau de suivi. Audit en cours avec la DAF.

## 3. Chronologie des événements (clé pour le diagnostic)

1. **Mars 2025** : refonte du site par une agence « très DA, pas hyper UX/UI ». Flore absente à ce
   moment-là ; migration GA4 laissée en friche (tags manquants, funnel par device impossible).
2. **Octobre 2025** : bascule Global-e. Lancement raté au départ (« grosse chute »), corrigé en
   retravaillant prix all-in (COF) et seuils — notamment UK.
3. **Novembre 2025** : changement de prestataire trafic payant (acquisition de nouveaux clients).
4. **Jan–avril 2026** : le checkout completion s'installe à 28 % vs 34 %, **sur tous les pays**,
   y compris la France qui n'a pas Global-e.

## 4. Diagnostic — par ordre de probabilité × impact

### A. Choc frais de port / taxes révélés trop tard (cause n°1 probable, surtout US/JP)
Le client US découvre **35 $ de livraison + state taxes** seulement après avoir saisi son adresse,
au refresh du checkout. C'est le moment exact du drop. Aggravant : le seuil de gratuité (450 $) est
si haut qu'il ne « sauve » presque personne (AOV 300 $).

### B. Seuil de livraison gratuite mal calibré
450 $ = **1,5× l'AOV**. La pratique courante est **juste au-dessus de l'AOV (~1,1–1,2×)** pour
encourager l'upsell sans paraître inaccessible. À 450 $, le seuil ne joue plus son rôle d'incitation —
il est perçu comme « pas pour moi ». Et il n'y a **pas de jauge** (« plus que X $ pour la livraison
offerte ») dans le panier.

### C. Micro-frictions post-refonte + réassurance/BNPL invisibles (mobile first)
La baisse **France** (39→35 %) sans Global-e ni frais surprises pointe vers la refonte de mars : une
UX pensée image, non auditée en conversion, sur un trafic à 80 % mobile/iPhone. S'ajoute l'absence
de réassurance visible (retours 14 j, délais, paiement sécurisé) et de mention du paiement fractionné
(Alma/Klarna actifs mais cachés) sur PDP/panier/checkout.

### D. Pas de source de vérité data (cause aggravante, pas déclencheuse)
GA4 cassé depuis la refonte → impossible d'isoler le drop par device/étape/pays, gros écarts
GA vs Shopify (confirmé par l'analyse de Flore du 22/05). Tant que ce n'est pas réparé, chaque
débat (Plus ? prix US ? Global-e ?) reste idéologique.

### Non-causes probables (à ne pas sur-traiter)
- **Le checkout Shopify lui-même** : standardisé, robuste, connu des clientes (qui achètent
  beaucoup en ligne). Le verrouillage est plutôt un atout.
- **« Trop de champs à remplir »** : Shop Pay / Apple Pay / autofill couvrent déjà ce sujet.
- **La sécurité de paiement** : clientèle jeune et digitale, réassurance « paiement sécurisé »
  utile mais pas centrale (mon point au call).
- **Les retours produits** : taux structurellement bas (3–4 %).

## 5. Tensions / décisions en suspens chez eux

1. **Shopify Plus** (350 → ~2 300–2 500 €/mois) : envie d'outils (Pixels, Checkout Extensibility),
   mais ROI à prouver. Offre en cours repérée par Flore : **Plus au prix d'Advanced pendant 2 mois,
   réversible**. Sa question : que conserve-t-on des customisations checkout si on redescend ?
2. **Prix US +17 % vs +30 %** : non tranché, jamais testé. Le concurrent encaisse plus et finance
   un seuil livraison agressif avec la marge.
3. **Global-e** : « payer 8 % du CA pour aucun gain a priori » (Achille) vs « on ne peut pas faire
   sans pour les US/Japon » (consensus de fin de call). Échéance contrat : **octobre 2026**.
4. **Stack d'apps** : écrémage en cours avec la DAF, personne ne sait ce que font certaines apps.
5. **Pas de dev** : besoin récurrent d'aide pour les modifications de thème/site.

## 6. Ce que j'ai dit / promis au call (engagements de Tom)

- Revoir leurs chiffres avec **Eva** (notre experte e-commerce) : êtes-vous dans la fourchette ?
- Faire la **simulation ROI Shopify Plus** (à partir de quel uplift ça paye).
- Faire une **veille apps** : A/B test (la nouvelle app gratuite Shopify), jauge livraison,
  upsell/cross-sell, analytics checkout (PrettyDamnQuick).
- Leur demander : taux de conversion par étape, drops livraison/paiement, trafic, seuils — fait,
  Flore a envoyé sa prés (29/04) puis son analyse GA (22/05). Nicolas a proposé un **accès Shopify**
  (à activer !).
- Best practices à copier : **Fusalp** (réassurance sobre sous le récap), **The Bradery** (checkout
  très optimisé), marques cosmétiques agressives (avis qui défilent, upsell sous le sous-total).
- Sur Global-e : **ne pas couper**, mais les « faire chier » → best practices, benchmarks, séances
  de travail seuils par pays.

## 7. Questions restées ouvertes côté CIBYN (mails post-call, sans réponse à date)

- **07/05 (Flore)** : a) besoin d'autres infos de notre côté ? b) widgets Alma/Klarna dans le
  parcours — avis ? c) offre Shopify Plus à prix Advanced 2 mois : les modifs checkout
  survivent-elles à un retour sur Advanced ?
- **22/05 (Flore)** : analyse funnel GA 2025/2026 envoyée (PPTX), gros écarts GA vs Shopify,
  funnel US commencé. *Mail étoilé, toujours sans réponse — c'est le déclencheur naturel de notre
  livrable.*
