# 03 — Réponses aux questions en suspens de Flore + draft de mail

Deux mails de Flore attendent une réponse : le **07/05** (Shopify Plus essai, Alma/Klarna,
« besoin d'autres infos ? ») et le **22/05** (analyse funnel GA, étoilée, sans réponse).

---

## Réponses sur le fond

### 1. « Les modifs checkout faites pendant l'essai Shopify Plus sont-elles conservées si on revient sur Advanced ? »

Réponse courte : **rien n'est supprimé, mais tout ce qui est exclusif à Plus cesse de
s'appliquer dès le retour sur Advanced.**

Dans le détail :
- Les **customisations du checkout** (Checkout UI extensions, branding du checkout, blocs de
  réassurance/upsell dans le checkout, Shopify Functions sur le checkout, Pixels avancés)
  sont des **fonctionnalités Plus** : en redescendant, elles se **désactivent** — le checkout
  redevient le checkout standard. La configuration reste généralement stockée (côté apps et
  côté Shopify), donc en cas de re-upgrade plus tard, on ne repart pas de zéro.
- Ce qui est fait **hors checkout** (thème, PDP, panier, bandeaux, widgets BNPL, jauge
  livraison) n'a rien à voir avec Plus : ça reste acquis quoi qu'il arrive.
- Conseil : **faire confirmer par écrit par le support Shopify**, dans le cadre de l'offre,
  la liste exacte de ce qui se désactive au downgrade. (La réponse d'une IA en screenshot ne
  vaut pas engagement de Shopify :))

**Mon avis sur l'essai 2 mois** : bonne opportunité, mauvais timing si on le prend tout de
suite. Sans GA4 réparé, on ne saura pas lire l'uplift, et 2 mois c'est court. Séquence
recommandée : retagging GA4 + quick wins hors checkout (qui ne dépendent pas de Plus)
→ **ensuite** déclencher l'essai avec un plan de test précis du checkout (réassurance, BNPL,
upsell dans le checkout) et une mesure propre avant/après. Là, l'essai devient une vraie
expérience à ~0 € au lieu d'un pari.

### 2. « Widgets Alma / Klarna dans le parcours ? »

Oui, clairement — c'est dans le top 3 des quick wins :
- **PDP** : mention sous le prix (« ou 3× 113 € sans frais avec Alma » / Klarna selon le marché).
- **Panier/drawer** : rappel au moment où le montant fait hésiter.
- Attention à la **cohérence par marché** : Alma pour FR/EU, Klarna pour US/UK — les apps
  on-site messaging des deux gèrent le ciblage par devise/pays. Vu l'AOV (200–300 €/$),
  c'est exactement le panier où le fractionné débloque l'achat.
- Dans le checkout lui-même, l'affichage dépend des moyens de paiement actifs (et de Global-e
  sur les marchés qu'il opère) — à vérifier marché par marché avec leur account manager.

### 3. « As-tu besoin de plus d'infos de notre côté ? »

- L'**accès Shopify** (collaborateur, lecture analytics) que Nicolas a proposé au call.
- Les **exports Shopify natifs** : conversion par étape de checkout, par pays et par device,
  jan→mai 2025 vs 2026 (Shopify est la source de vérité tant que GA4 boite).
- La **distribution des paniers par pays** (pour calibrer les seuils).
- Le **coût logistique réel par zone** (pour le seuil plancher).
- Les échanges Global-e sur les seuils (Flore avait proposé de les transférer).

---

## Draft de mail (à adapter / envoyer depuis tombenabou@gmail.com)

> **À** : Flore — **Cc** : Achille, Nicolas, Colombe, Hermine
> **Objet** : Re: ANALYSE TAUX DE CONVERSION SUITE — retours + plan d'action
>
> Hello Flore,
>
> Merci pour les deux analyses (et désolé du délai !). J'ai pris le temps de tout reprendre
> à froid — le call, vos chiffres, et une passe de benchmark. Je vous ai préparé un deck de
> synthèse avec un diagnostic et un plan en 3 vagues, je vous le partage [ici / en PJ].
>
> En très court :
> 1. Votre problème est concentré au checkout (34 % → 28 % de finalisation), partout, y
>    compris la France sans Global-e → ça pointe vers des causes transverses : frais/taxes
>    découverts trop tard, seuil de livraison US trop haut (450 $ pour un AOV de 300 $),
>    réassurance et paiement fractionné invisibles, et des micro-frictions mobiles héritées
>    de la refonte.
> 2. Les plus gros leviers ne nécessitent PAS Shopify Plus : annoncer les frais tôt
>    (bandeau/PDP/panier), jauge « plus que X $ pour la livraison offerte », seuil US
>    recalibré vers ~330–350 $, réassurance sobre type Fusalp, widgets Alma/Klarna sur
>    PDP + panier (réponse à ta question : oui, fonce — Alma FR/EU, Klarna US/UK).
> 3. Avant tout ça : finir le retagging GA4 (ton chantier) + brancher Microsoft Clarity
>    (gratuit) pour voir les frictions mobiles. Sans mesure fiable, aucun débat ne se tranche.
> 4. Shopify Plus : rien ne se perd « physiquement » au retour sur Advanced, mais toutes les
>    customisations checkout (exclusives Plus) se désactivent. Mon conseil : gardez l'offre
>    2 mois sous le coude et déclenchez-la après les vagues 1–2, avec un plan de test précis —
>    sinon l'essai ne sera pas lisible. Le calcul de ROI est dans le deck (break-even à
>    ~+0,2 pt de finalisation : atteignable, mais autant le prouver proprement).
> 5. Global-e : on garde, mais on les met sous pression (benchmarks, séance seuils par pays,
>    QBR) et on prépare le dossier de décision avant l'échéance d'octobre.
>
> Pour avancer, il me faudrait : l'accès Shopify dont parlait Nicolas, l'export conversion
> par étape/pays/device (Shopify), la distribution des paniers par pays, et vos coûts
> logistiques par zone.
>
> Dispo pour un point de 45 min la semaine prochaine pour dérouler le deck ensemble ?
>
> Tom
