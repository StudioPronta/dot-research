# Profils de la Démo GEO · plan déposé avant d'ouvrir les données

Laboratoire Studio Pronta · protocole SP-GEO-001 v1.0, point 1
Version 1 · 14.12.2026, 23 h 20 (heure de Sofia)
Ce document est figé avant toute lecture des corpus. Toute modification ultérieure sera datée et justifiée en bas de page.

## Question

Quand une personne demande à une IA de recommander un garage, ou plus largement un professionnel local, quelles attentes exprime-t-elle ?

## Ce que nous abandonnons et pourquoi

La version du 14.12.2026 (suggestions Google à partir de 24 débuts de phrase choisis par nous, classées dans la grille SERVQUAL) est abandonnée. Deux défauts : nous choisissions les débuts de phrase, donc ce qui entrait dans les données, et nous imposions la grille de tri avant de regarder. Les données brutes et le script de cette version restent archivés dans ce dossier.

## Sources

- Source principale : WildChat-1M (Zhao et al., ICLR 2024, licence ODC-BY) et LMSYS-Chat-1M (Zheng et al., ICLR 2024, accord de licence à accepter). Vraies conversations avec des IA, recueillies avec le consentement des utilisateurs.
- Contrôle croisé, plus tard : avis clients publics sur des garages.

## Sélection, fixée maintenant

1. Langues traitées séparément : fr, de, en, es, bg, zh. Jamais de traduction entre langues.
2. On retient le premier message de l'utilisateur de chaque conversation.
3. Filtre d'entrée : le message demande une recommandation, un choix ou une comparaison de professionnel ou de commerce local. La liste de mots déclencheurs par langue est publiée avec ce plan, avant l'extraction.
4. Deux niveaux : garages et réparation automobile d'abord ; si moins de 100 messages dans une langue, élargissement à tous les services locaux, déclaré comme tel.
5. Doublons exacts retirés. Données personnelles retirées avant tout codage.

## Construction des catégories

1. Analyse thématique inductive (Braun et Clarke, 2006) : les catégories sortent des messages, aucune grille de départ.
2. Phase 1 : un codeur lit un échantillon tiré au sort (graine publiée) et propose un guide de codage.
3. Phase 2 : deux codeurs humains codent séparément un nouvel échantillon tiré au sort, sans voir le travail de l'autre.
4. Accord mesuré par le kappa de Cohen. Seuil : 0,80. En dessous, le guide est revu et la phase 2 recommence sur un nouvel échantillon. Chaque essai est publié.
5. Arrêt du codage : quand 50 messages consécutifs n'apportent aucune nouvelle catégorie (saturation).
6. Une catégorie devient un profil si elle regroupe au moins 5 % des messages codés dans la langue. Le nombre de profils découle de cette règle.
7. Une IA peut servir de troisième codeur. Elle est déclarée comme telle et ne remplace aucun des deux codeurs humains.

## Contrôle après coup

On compare les catégories obtenues aux cinq dimensions de SERVQUAL (Parasuraman, Zeithaml et Berry, 1988). Si elles se recoupent, c'est un argument de validité. Sinon, on le publie tel quel.

## Limites connues dès maintenant

- Corpus de 2023 et 2024, utilisateurs de services gratuits : population non représentative.
- Peu de messages possibles dans certaines langues (bg notamment).
- Questions écrites seulement : la voix n'est pas couverte par ces corpus.

## Codeurs

- Codeur 1 : Laboratoire Studio Pronta.
- Codeur 2 : chercheur extérieur, recruté via le formulaire Collaborer. Son nom sera publié avec son accord.

## Modifications

- 14.12.2026, 23 h 20 : codeurs. Les IA disponibles (Gemini, Perplexity, Mistral) codent séparément en plus des codeurs humains ; un codeur humain extérieur contrôle un échantillon tiré au sort. Raison : démarrer sans attendre un recrutement ; référence Gilardi et al., PNAS 2023.
- 14.12.2026, 23 h 42 : la licence LMSYS-Chat-1M interdit toute transmission. Les textes LMSYS ne seront pas publiés (identifiants et codage seulement) et le codeur extérieur devra obtenir son propre accès.

