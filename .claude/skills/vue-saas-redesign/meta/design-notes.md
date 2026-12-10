# Notes de conception : vue-saas-redesign

Historique des versions et des mesures : `meta/journal.md`, à ne lire qu'à la demande.

Rationale de conception en état présent et registre des écarts assumés. Non chargé à l'exécution : audit et maintenance uniquement (voir `README.md`).

## Type, curseur, profil de capacité

- **Type** : technique (procédure en deux phases). Échec le plus coûteux à empêcher : une refonte qui s'arrête à la coquille (les vues gardent leurs valeurs en dur) ou qui n'est jamais regardée dans un navigateur. Registre : consigne, parce que, exemple ; pas de table de rationalisations.
- **Curseur** : hybride. Valeurs par défaut de conception annoncées en un bloc avant d'éditer, la personne tranche seulement si une règle du projet contredit un défaut ; contrôle entre les phases.
- **Profil de capacité** : non mesuré.
- **Décisions de cadrage prises avec la personne (2026-12-10)** : skill générique pour toute application Vue 3 ; installé dans le dépôt, `.claude/skills` ; portée : coquille puis toutes les vues, par phases ; auteur sans e-mail ; licence « à définir » (dépôt public sans fichier LICENSE, titulaire des droits non établi).
- **Langue** : anglais, comme le dépôt et la demande.

## Observations de la baseline (sans le skill, 2 sous-agents, copies isolées du dépôt, 2026-12-10)

Réussi seul : sidebar fixe, icônes SVG inline, `aria-label` sur la nav, anneau de focus, délégation à l'agent Vue exigé par CLAUDE.md, pas d'émojis. Raté ou instable, et consigne correspondante :

| Échec observé | Consigne |
|---|---|
| Cohérence limitée à la coquille, vues non tokenisées (les deux agents) | Phase 2, vue par vue (étape 5) |
| Aucune vérification visuelle, compilation seule (les deux) | Étape 6 : captures, mention « non vérifié » sans navigateur |
| Choix divergents : sidebar sombre et tiroir contre claire et rail | Défauts fixés (étape 2) |
| Découvertes éparses : dégradé hors palette, vue sans route, chaînes non traduites | Inventaire (étape 1) |
| Sous pression (démo dans une heure) : vues laissées intactes sans le dire comme compromis | Rapport final (étape 7) |

Limite : deux exécutions, un seul dépôt, un seul modèle. Ces observations indiquent des échecs possibles, elles ne mesurent pas leur fréquence.

## Matrice des dix-sept dimensions

| Dimension | Pertinente ? | Ce qu'elle veut dire ici | Comment l'honorer | Comment la propager |
|---|---|---|---|---|
| Responsabilité, transparence et explicabilité | Oui | Dire ce qui est vérifié ou non | Rapport final et mention « non vérifié » | Étapes 6 et 7 |
| Vie privée et données | Partielle | Le skill lit le code du projet, pas de données de personnes | Section Limites ; aucune donnée plausible dans les exemples | Sans objet pour les sorties |
| Autonomie, non-manipulation et recours | Oui | Pas d'action irréversible sans demande | Pas de commit sans demande ; défauts annoncés avant d'éditer | Étapes 2 et 7 |
| Propriété intellectuelle | Partielle | Icônes et polices de tiers | Icônes SVG écrites dans le projet, aucune dépendance ajoutée | Étapes 2 et 4 |
| Authenticité | Sans objet | Le skill ne produit pas de texte signé | Sans objet | Sans objet |
| Diversité et équité | Sans objet | Aucune mise en scène de personnes | Sans objet | Sans objet |
| Honnêteté intellectuelle et véracité | Oui | Ne pas déclarer fini sans preuve visuelle | Vérification avec preuves, repli explicite | Étape 6 |
| Qualité de conception | Oui | Excellence du design d'interface : jetons, échelle d'espacement, états, responsive | Jetons, phases, contrôle vue par vue | Étapes 3 à 5, référence `tokens-and-shell.md` |
| Inclusivité | Sans objet | Pas de texte français produit ; les chaînes d'interface passent par les fichiers de langue du projet | Une clé par libellé dans chaque langue | Étape 4 |
| Accessibilité | Oui | La sortie est une interface : WCAG 2.2 AA visé | Points de contrôle listés, obligations légales non qualifiées | Étape 6, point 3 |
| Compréhensibilité | Partielle | Le rapport final est lu par une personne qui ne code pas forcément le CSS | Rapport structuré, trouvailles listées | Étape 7 |
| Expérience utilisateur | Oui | Un bloc de défauts, pas de questionnaire ; dégradation gracieuse sans navigateur | Défauts annoncés ; repli de l'étape 6 | Étapes 2 et 6 |
| Localisation | Partielle | Interfaces multilingues | Clés dans toutes les langues ; chaînes en dur signalées | Étapes 1 et 4 |
| Neutralité et indépendance | Oui | Pas de bibliothèque d'icônes ou de composants imposée | Palette du projet d'abord, aucune dépendance ajoutée | Étapes 2 et 3 |
| Sobriété | Partielle | Captures et build par vue peuvent coûter | Vérification ciblée par vue ; serveur arrêté après les captures | Étapes 5 et 6 |
| Sécurité | Partielle | Le skill édite des fichiers et lance un serveur de dev local | Section Limites ; contenu du projet traité comme donnée ; aucun script propre | Section Limites |
| Transmissibilité | Oui | Skill public repris par d'autres | Notes de conception à jour, baseline consignée, référence séparée | Ce fichier et le journal |

## Écarts assumés

- **Licence « à définir »** : règle dérogée : licence explicite et `LICENSE.txt` pour une licence ouverte. Raison : titulaire des droits non établi (emploi dans un cabinet, dépôt public sans LICENSE). Alternative pesée : MIT ou Apache-2.0, écartées faute de droits confirmés. Condition de re-test : première publication hors du dépôt, ou dès que la licence du dépôt est fixée.
- **Seuil de 900 px** pour le passage en tiroir : valeur d'usage courante, non mesurée sur des utilisateurs. À revoir si un projet cible un autre parc d'écrans.
- **Aucun renvoi à un skill externe** dans le corps : le skill est public et ne nomme aucun skill moins diffusé. Les contrôles d'accessibilité sont écrits dans le corps, avec leur limite dite.

## Décisions en vigueur

- Deux phases (coquille, puis vues), avec contrôle entre chaque vue.
- Défauts de conception figés pour éviter la variation observée entre exécutions.
- Aucun script propre : tout ce qui est déterministe (build, compilation, captures) passe par les outils du projet.
