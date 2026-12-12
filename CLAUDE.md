# block-dropshipping — objectif du projet

## But
Maintenir une **blocklist de sites de dropshipping abusif, principalement francophones**
(France, Belgique, Suisse, Québec), utilisable directement dans des filtres DNS / bloqueurs
de pub : **AdGuard** (Home, DNS, extension), uBlock Origin, Pi-hole (via conversion), etc.

Cible : des boutiques souvent **légales** mais commercialement très limites, qui piègent des
gens de bonne foi (souvent des seniors via pubs Facebook/Instagram) :
- produits AliExpress / Temu / Alibaba revendus 3 à 10× leur prix ;
- fausse origine française/belge (« artisan », « entreprise familiale », « made in France ») alors
  que la société est à Hong Kong, en Chine, à Dubaï… ;
- retours imposés vers la Chine à la charge du client, remboursements partiels ;
- faux concours Lépine, faux avis, faux « -70 % », fausses ruptures de stock, photos IA ;
- usurpation ou imitation de marques connues ;
- non-livraison pure (arnaques) — à garder dans une section séparée.

**Hors périmètre** : le dropshipping honnête (prix cohérent, origine annoncée, SAV correct),
les grandes marketplaces (AliExpress, Temu, Shein, Amazon…), les marques réelles.

## Fichier de la liste
- `dropshipping.txt` — format AdGuard / Adblock : une règle `||domaine^` par ligne.
- Commentaires avec `!`. Chaque domaine précédé d'un commentaire court : **le motif + la source**.
- Classement par sections thématiques (tech/santé, maison/jardin, orthopédique, mode, arnaques
  pures, NL/BE…). Garder l'ASCII (pas d'accents) pour la compatibilité maximale.
- Mettre à jour `! Last modified:` et `! Version:` dans l'en-tête à chaque modification.
- Pas de doublons (vérifier : `grep '^||' dropshipping.txt | sort | uniq -d`).

## Critères d'ajout (rester juste, éviter les faux positifs)
Un domaine n'est ajouté que s'il y a **au moins une source publique vérifiable** parmi :
- avis Trustpilot / Avis Vérifiés mentionnant Chine/Hong Kong, retour en Chine, produit AliExpress ;
- signal-arnaques.com, scamdoc.com (score très faible), arnaques-internet.info ;
- associations de consommateurs (UFC-Que Choisir, 60 Millions, Test-Achats, Consumentenbond),
  DGCCRF, presse (enquêtes dropshipping) ;
- preuve concrète : même produit/même photo trouvés sur AliExpress à prix bien plus bas,
  mentions légales pointant vers Hong Kong/Chine malgré une façade française.

Indices (insuffisants seuls, mais qui orientent la recherche) : Shopify + thème générique,
nom de domaine récent, pas d'adresse ni SIRET, compte à rebours de promo, « stock limité »,
avis tous 5 étoiles, même exploitant sous plusieurs noms.

En cas de doute → ne pas ajouter, ou noter le domaine dans `candidats.md` pour vérification.
Si un site est signalé à tort → le retirer rapidement.

## Sources « listes officielles » (à resynchroniser régulièrement)
- **Konsumentenschutz (CH)** : tableau d'environ 1 700 boutiques problématiques, dont environ 400 encore en ligne.
  La section correspondante de `dropshipping.txt` est **générée** par
  `python scripts/import_konsumentenschutz.py` (seulement les sites « online »). Ne pas l'éditer à la main ;
  pour un faux positif, l'ajouter à `EXCLUDE` dans le script.
- **SPF Économie (BE)** : liste des sites suspects (captcha, à lire à la main).
- **Verbraucherzentrale (DE)** : warnung.fakeshop-finder.de (pistes pour les boutiques DE/CH).

## Méthode de recherche de nouveaux sites
- Recherches type : « avis [site] retour Chine », « dropshipping arnaque avis », « concours Lépine
  arnaque », « chaussures orthopédiques retour Chine », « site français Hong Kong avis ».
- Parcourir signal-arnaques.com, Trustpilot (catégories boutiques, avis 1 étoile), forums
  (60 Millions, Que Choisir, Reddit r/france, r/belgium), articles de presse.
- Chercher les sites « frères » : même exploitant, même mentions légales, même adresse de retour.
  Rechercher le nom de la société des mentions légales entre guillemets (ex. « CPM Consulting FZ LLC »,
  « Golo Group Limited ») : ça sort souvent tout le réseau.

## Inspection rapide d'une boutique Shopify (très efficace)
- `https://site/products.json?limit=250&page=N` donne **tout le catalogue, y compris les produits cachés** :
  nombre de produits (1 000 à 3 000 articles sans rapport = boutique fourre-tout), `product_type`
  incohérents avec la vitrine, `compare_at_price` (faux prix barré sur 100 % du catalogue = faux rabais),
  `created_at` (boutique créée il y a quelques semaines).
- `/policies/legal-notice`, `/policies/terms-of-service`, `/policies/shipping-policy`, `/policies/refund-policy` :
  société réelle, pays, « expédié depuis la Chine », adresse de retour.
- Deux boutiques au catalogue identique (mêmes titres, mêmes prix) = même exploitant, clones.
- Applis d'avis (Loox, Trustoo, Judge.me…) : servent souvent à importer de faux avis AliExpress.

## Dépôt
- GitHub : https://github.com/Jabby8/block-dropshipping
- URL d'abonnement (à coller dans AdGuard) :
  `https://raw.githubusercontent.com/Jabby8/block-dropshipping/main/dropshipping.txt`
