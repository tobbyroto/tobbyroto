# 02 — Plan d'action recommandé (3 vagues)

*Principe directeur : tout ce qui compte ici se fait **sans Shopify Plus**. Plus n'est envisagé
qu'en vague 3, sur preuve chiffrée. Et rien ne se décide tant que la mesure n'est pas réparée.*

---

## Vague 1 — Réparer la mesure (semaines 1–2, coût ≈ 0)

1. **Audit + retagging GA4** : événements e-commerce complets (`view_item`, `add_to_cart`,
   `begin_checkout`, `add_shipping_info`, `add_payment_info`, `purchase`), funnel par
   **device × pays × étape**. Outils : app de tracking dédiée (ex. Analyzify / Littledata) ou
   presta ponctuel. C'est le chantier que Flore a déjà identifié — il faut le finir, pas le contourner.
2. **Événements custom autour du moment de vérité** : sélection pays/région, refresh du prix
   livraison, timestamp d'abandon juste après l'affichage des 35 $. (Sans Plus, on n'a pas les
   Pixels checkout — mais Shopify expose les **customer events** de base + l'analytics natif
   par étape de checkout ; PrettyDamnQuick peut compléter.)
3. **Session replay mobile gratuit** : Microsoft Clarity (0 €) ou Hotjar sur le parcours
   PDP → panier → checkout, filtré iPhone. Objectif : voir de ses yeux les frictions post-refonte.
4. **Reporting hebdo standard** (1 page) : conversion globale, checkout completion par marché
   × device, AOV, part promo. Lu par Flore, partagé à tous. Sort les débats de l'idéologie.
5. **Activer l'accès Shopify proposé par Nicolas** pour qu'on regarde les funnels natifs ensemble
   (Shopify a un rapport « conversion par étape de checkout » fiable, lui).

**Critère de sortie : on sait dire où, quand, sur quel device et à quelle étape on perd les 6 points.**

## Vague 2 — Quick wins transparence & réassurance (semaines 2–6)

*Tout est faisable sur le plan Advanced, dans le thème (hors checkout).*

1. **Annoncer les frais tôt, partout** :
   - Bandeau header géolocalisé : « Livraison US 35 $ — offerte dès X $ ».
   - Rappel sur PDP (sous le prix) et dans le panier.
   - Objectif : tuer l'effet surprise au checkout — la cause n°1 du diagnostic.
2. **Jauge de livraison offerte dans le panier/drawer** : « Plus que X $ pour la livraison
   offerte » + cross-sell 1-clic juste en dessous (petits accessoires : pochettes, bandanas,
   trousses) pour franchir le seuil. Corriger les recos absurdes (lingettes avec une robe → ce
   widget est paramétrable par catégorie).
3. **Recalibrer le seuil US : 450 $ → ~330–350 $** (≈1,1–1,2× l'AOV de 300 $), et revue pays par
   pays (méthodo ci-dessous). C'est LE levier jamais exploité, dixit Nicolas lui-même.
4. **Réassurance sobre, style Fusalp** : sous le récap panier et sur PDP — retours 14 j,
   délais de livraison par zone, paiement sécurisé, broderie main à Paris (l'argument de marque
   est aussi une réassurance). Pas de surcharge : la DA reste premium.
5. **Rendre visible le paiement fractionné** : widgets on-site Alma (FR/EU) et Klarna (US/UK)
   sur PDP + panier — « ou 3× 113 € avec Alma ». Avec un AOV de 200–300 €/$, c'est exactement le
   panier où le BNPL débloque. (Réponse directe à la question de Flore du 07/05 : oui, fonce.)
6. **Mini-audit UX mobile de la refonte** : checklist panier→checkout sur iPhone (vitesse,
   sticky CTA, drawer panier, zoom produits, champs). Nourri par Clarity (vague 1).

**Mesure : comparaison avant/après par cohortes hebdo, par pays. Pas d'A/B test sur les prix ou
seuils (cf. méfiance légitime de Nicolas sur le cross-device) — on fait du séquentiel propre.**

## Vague 3 — Chantiers structurels (mois 2+)

### a) Seuil de livraison : méthodo de calibrage par pays
1. Distribution des paniers par pays (Shopify) → où est la masse, à combien du seuil actuel ?
2. Coût logistique réel par zone + marge brute → seuil plancher acceptable.
3. Cible initiale : **~1,1–1,2× AOV pays**.
4. Test **séquentiel** (2–3 semaines par variante, pas d'A/B split sur le prix), KPI :
   checkout completion, AOV, marge contributive (pas juste la conversion).
5. La jauge panier (vague 2) amplifie l'effet du nouveau seuil.

### b) Shopify Plus : l'équation, pas la religion
- Surcoût : ~+1 950–2 150 €/mois (≈ 25 k€/an) vs Advanced. (Tarifs 2026 : Plus ≈ 2 300 $/mois
  en engagement 3 ans, 2 500 $ en 1 an ; frais de carte un peu plus bas sur Plus, à intégrer.)
- Volume checkout annualisé : ~80 k sessions checkout/an × 28 % = ~22 400 commandes.
- **+1 point de completion ≈ +800 commandes/an ≈ +190 k€ de CA brut ≈ ~100–115 k€ de marge.**
- → Le break-even est à **~+0,2–0,25 point**. C'est peu… mais l'uplift ne vient que si on a
  des choses à mettre dans le checkout (réassurance, BNPL, upsell, Pixels) **et** une mesure
  fiable pour le constater. D'où l'ordre : vagues 1–2 d'abord.
- **L'offre « Plus au prix d'Advanced 2 mois »** est une vraie opportunité de test quasi gratuit,
  à une condition : GA4 réparé avant, sinon le test ne sera pas lisible. Voir `03_reponse_flore.md`
  pour ce qui se conserve/se perd en cas de retour à Advanced.

### c) Prix US (+17 % vs +30 %) : tester, pas trancher
- Le concurrent à +30 % finance son seuil agressif avec la marge. CIBYN n'a jamais testé.
- Piste : test de **price elasticity** par segments de produits (ex. nouveautés à +22–25 %)
  via un outil dédié (Intelligems est la référence pour le price testing Shopify, fonctionne
  hors Plus — à valider en veille), ou à défaut un séquentiel par collection.
- KPI : marge totale (conversion × volume × marge unitaire), pas la conversion seule.

### d) Global-e : garder sous contrainte de résultats, préparer octobre
- **Ne pas couper court terme** (douanes US, Japon, devises = irremplaçable à leur taille).
- Exiger : QBR trimestriel, benchmarks de leur portefeuille (ils voient tout le marché),
  séance de travail seuils/pays, et un chiffrage de **valeur incrémentale** (uplift conversion
  international vs coût 6–8 %).
- Construire le **dossier de décision avant l'échéance d'octobre 2026** : alternatives
  (Shopify Managed Markets — opéré par Global-e mais ~6,5 % + change, Zonos, DDP via
  transporteur), coût total comparé, risques opérationnels.

### e) Audit du stack d'apps (avec la DAF / Hermine)
- Inventaire coût × usage × impact ; couper le gris inconnu ; vérifier le périmètre réel de
  Joor (~11 k$ — wholesale B2B : le garder se juge sur le canal B2B, pas sur l'e-shop).
- Règle : une app = un KPI propriétaire + un owner, sinon out.

## Gouvernance proposée

- **Hebdo 30 min** : lecture du reporting conversion (Flore), décisions de test.
- **Mensuel** : revue des vagues avec Achille/Nicolas/Colombe + moi (et Eva côté chiffres).
- Chaque test : une fiche (hypothèse, variante, dates, KPI, résultat, décision). Simple mais tenu.

## Estimation d'impact (ordres de grandeur honnêtes)

| Levier | Hypothèse d'uplift checkout completion | CA brut annuel |
|---|---|---|
| Transparence frais + jauge + seuil US recalibré | +2 à +4 pts | +380 à +760 k€ |
| Réassurance + BNPL visibles | +0,5 à +1,5 pt | +95 à +285 k€ |
| Corrections UX mobile post-refonte | +0,5 à +1 pt | +95 à +190 k€ |
| **Total plausible (retour vers 32–34 %)** | **+4 à +6 pts** | **≈ +0,8 à +1,2 M€** |

*Hypothèses : ~80 k sessions checkout/an, AOV ~240 €. Ces chiffres servent à prioriser, pas à promettre.*
