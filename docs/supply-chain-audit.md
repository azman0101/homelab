# Auditeur d'incidents supply chain

L'auditeur [`scripts/supply-chain-audit.py`](../scripts/supply-chain-audit.py)
applique une politique versionnée et fonctionne uniquement avec la bibliothèque
standard Python. Il ne télécharge ni n'exécute de code tiers pendant le contrôle.

La politique [`.github/supply-chain-policy.json`](../.github/supply-chain-policy.json)
contient actuellement la quarantaine **HCSEC-2026-64**, publiée par HashiCorp le
7 décembre 2026 après la détection d'une activité potentiellement malveillante
dans ses systèmes CI. Sa source est liée directement dans la politique.

## Contrôles bloquants

L'auditeur échoue si :

- une image `FROM` n'est pas épinglée par digest SHA-256 ;
- une action GitHub externe n'est pas épinglée par SHA de commit complet ;
- un répertoire Terraform déclarant des providers n'a pas de
  `.terraform.lock.hcl`, ou si ce verrou ne contient pas les checksums `h1` et
  `zh` de chaque provider ;
- un téléchargement HashiCorp officiel n'est pas suivi d'une vérification
  SHA-256 explicite ;
- une dépendance structurée (image, provider Terraform, action GitHub ou hôte de
  téléchargement) appartient à un fournisseur placé en quarantaine ;
- un indicateur de compromission configuré est trouvé dans le dépôt ou dans les
  journaux fournis avec `--scan-path` ;
- la date de revue d'un incident actif est dépassée.

La date de revue est volontairement *fail closed*. Son expiration n'enlève jamais
une quarantaine : elle bloque les workflows jusqu'à ce qu'un mainteneur consulte
le bulletin, actualise les IoC et repousse `review_after`. Le passage à
`resolved` doit être motivé par une mise à jour officielle. Les IoC restent
recherchés même après la levée de la quarantaine.

## Exécution

Audit du dépôt :

```sh
python3 scripts/supply-chain-audit.py --root .
```

Audit du dépôt et d'exports de journaux DNS, proxy, pare-feu ou SIEM :

```sh
python3 scripts/supply-chain-audit.py --root . \
  --scan-path /chemin/vers/dns.log \
  --scan-path /chemin/vers/export-proxy/
```

Les formes brutes et défangées (`[.]`, `(.)` ou `{.}`) des IoC sont reconnues.
Une sortie exploitable par un autre outil est disponible avec `--format json`.
Les fichiers binaires et les fichiers texte de plus de 20 Mio sont ignorés.

La sortie d'un autre outil peut aussi être contrôlée sans fichier temporaire :

```sh
gh run view RUN_ID --repo azman0101/homelab --log \
  | python3 scripts/supply-chain-audit.py --root . --scan-stdin
```

## Intégration CI

Le contrôle est exécuté :

- quotidiennement et à chaque push sur `main` par
  `supply-chain-audit.yml` ;
- après l'embargo, avant la construction du contenu d'une PR ;
- avant chaque construction et publication d'image ;
- avant la création du jeton de release et des tags automatiques.

Les PR ne sont toujours pas récupérées avant la fin de l'embargo. Les erreurs
sont publiées sous forme d'annotations GitHub Actions et le processus retourne
un code non nul.

## Mise à jour d'un incident

1. Consulter la source officielle et rechercher une modification du bulletin.
2. Ajouter ou retirer les espaces de noms affectés et compléter `indicators`.
3. Garder `status: active` et `enforcement: block` tant que l'enquête continue.
4. Repousser `review_after` à une date proche pour imposer une nouvelle revue.
5. Ne passer à `resolved` qu'après confirmation officielle ; ne pas supprimer
   l'incident, afin de conserver la détection historique de ses IoC.

Les tests de non-régression s'exécutent avec :

```sh
python3 -m unittest discover -s scripts/tests -v
```
