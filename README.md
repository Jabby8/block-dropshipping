# block-dropshipping

Blocklist de **boutiques de dropshipping abusif francophones** : produits AliExpress/Temu
revendus à prix gonflés, fausse origine française ou belge, retours imposés vers la Chine,
faux concours Lépine, faux avis…

Chaque domaine est appuyé par des plaintes publiques (Trustpilot, signal-arnaques.com,
associations de consommateurs). Voir les commentaires dans la liste.

La liste reprend aussi les boutiques encore en ligne du tableau publié par la
[Stiftung für Konsumentenschutz](https://www.konsumentenschutz.ch/online-ratgeber/dropshipping-die-stolpersteine-beim-onlinehandel-mit-billigware-aus-china/)
(Suisse), resynchronisable avec `python scripts/import_konsumentenschutz.py`.

## Utilisation

URL de la liste :

```
https://raw.githubusercontent.com/Jabby8/block-dropshipping/main/dropshipping.txt
```

- **AdGuard Home** : Filtres → Listes de blocage DNS → Ajouter une liste → URL ci-dessus.
- **AdGuard (appli / extension)** : Filtres → Filtres personnalisés → Ajouter un filtre → URL.
- **uBlock Origin** : Tableau de bord → Listes de filtres → Importer → URL.

Format : `||domaine^` (bloque le domaine et ses sous-domaines).

## Signaler un site / un faux positif

Ouvrez une *issue* avec le domaine et un lien vers une source publique (avis, signalement,
article). Un site signalé à tort sera retiré.
