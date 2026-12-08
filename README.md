# ElasriDask

Logiciel de bureau à distance personnel, basé sur le code open source de
[RustDesk](https://github.com/rustdesk/rustdesk) (version 1.4.9), avec son
propre nom, son propre logo et son propre installeur Windows.

## Contenu

| Fichier | Rôle |
|---|---|
| `branding/config.json` | Nom de l'application, éditeur, description |
| `branding/logo.svg` + icônes | Logo et icônes (application, barre des tâches, raccourcis) |
| `branding/apply_branding.py` | Applique le nom et le logo au code source RustDesk |
| `.github/workflows/build-elasridask.yml` | Compile l'installeur Windows sur GitHub (gratuit) |

## Obtenir l'installeur (une seule fois, ~1 h de compilation)

1. Créez un compte sur [github.com](https://github.com) si vous n'en avez pas.
2. Créez un nouveau dépôt **public** nommé `ElasriDask`
   (public = minutes de compilation gratuites et illimitées).
3. Cliquez sur **« uploading an existing file »** et glissez-y **tout le contenu**
   de ce dossier, y compris le dossier caché `.github`, puis **Commit changes**.
   > Si le dossier `.github` n'apparaît pas dans l'Explorateur Windows :
   > Affichage → cocher « Éléments masqués ».
4. Ouvrez l'onglet **Actions** → **Construire ElasriDask** → **Run workflow**.
5. Au bout d'environ une heure, la page **Releases** du dépôt contient :
   - `ElasriDask-1.4.9-x86_64.exe` : lance l'application sans installation,
     avec un bouton « Installer » à l'intérieur ;
   - `ElasriDask-1.4.9-x86_64.msi` : installeur Windows classique.

## Utilisation

1. Installez ElasriDask sur chacun de vos PC.
2. Sur le PC à contrôler, notez l'**ID** affiché et définissez un
   **mot de passe permanent** (Paramètres → Sécurité).
3. Sur l'autre PC, saisissez cet ID, puis le mot de passe.

Les connexions passent par les serveurs publics gratuits de RustDesk.

## Bon à savoir

- **Avertissement Windows SmartScreen** : l'exécutable n'est pas signé
  numériquement (un certificat coûte ~200 €/an). Au premier lancement :
  « Informations complémentaires » → « Exécuter quand même ».
- **Changer le nom ou le logo** : modifiez `branding/config.json` ou remplacez
  les fichiers d'icône, puis relancez le workflow.
- **Mettre à jour RustDesk** : changez `RUSTDESK_REF` et `VERSION` dans le
  workflow (ex. `1.4.10`), puis relancez-le.
- **Licence** : RustDesk est sous licence AGPL-3.0. Pour un usage personnel,
  il n'y a rien à faire ; si vous distribuez ElasriDask à d'autres personnes,
  laissez ce dépôt public (il contient vos modifications).
