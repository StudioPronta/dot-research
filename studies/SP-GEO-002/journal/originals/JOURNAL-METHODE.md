# Profils de la Démo GEO · journal de méthode

Laboratoire Studio Pronta · SP-GEO-001 v1.0
Ce journal note chaque décision, chaque erreur et chaque incident, dans l'ordre, avec la date et l'heure (Sofia, UTC+2). Il sert à expliquer la procédure et à permettre la critique. Rien n'en est effacé : une correction s'ajoute, elle ne remplace pas.

## 1. Version abandonnée : 12 archétypes de marque (avant le 14.12.2026)

- Ce qui existait : la démo de l'accueil montrait 12 profils, repris des archétypes de marque de Mark et Pearson (2001), dessinés avec les personnages de DOT.
- Pourquoi c'était faux : ces archétypes décrivent la personnalité d'une marque, pas les attentes d'un client. Leur validité empirique est peu étudiée et les résultats sont contradictoires. Le chiffre 12 n'avait aucune justification. Les personnages DOT créaient en plus une confusion avec les 8 tons de DOT Research.
- Décision du 14.12.2026, 22 h 54 : retrait des personnages DOT et des 12 archétypes.

## 2. Version abandonnée : suggestions Google classées avec SERVQUAL (14.12.2026, 22 h 56 à 23 h 13)

- Méthode : 24 débuts de phrase choisis par nous, 206 suggestions Google en français, 146 retenues, classées par règles de mots dans les 5 dimensions de SERVQUAL (Parasuraman, Zeithaml et Berry, 1988), plus deux catégories hors grille (prix, services précis). Résultat : 6 profils. Mis en ligne avec une encoche explicative.
- Critique, formulée par Michael Philippe à 23 h 13 : méthode attaquable « en 2 secondes ». Nous choisissions nous-mêmes ce qui entrait dans les données (les débuts de phrase) et la grille de tri (SERVQUAL) avant de regarder. Nous retrouvions donc ce que nous y avions mis. Un seul codeur. Recherches Google, pas questions posées à une IA.
- Décision à 23 h 17 : démo masquée sur l'accueil (code conservé), méthode abandonnée. Fichiers conservés dans ce dossier : brut-2026-12-14.json, classement.py, classement-brut-2026-12-14.json.

## 3. Nouvelle méthode, plan déposé avant les données (14.12.2026, 23 h 20)

- Fichier : PLAN-AVANT-DONNEES-2026-12-14.md, empreinte SHA-256 dans PLAN.sha256.
- Sources : WildChat-1M et LMSYS-Chat-1M, vraies conversations avec des IA.
- Catégories construites à partir des messages (analyse thématique inductive, Braun et Clarke 2006), deux codeurs humains indépendants, kappa de Cohen ≥ 0,80, profil si ≥ 5 % des messages, arrêt à saturation, SERVQUAL seulement en contrôle final.
- Limite connue : tant que le plan n'est pas déposé sur Zenodo, sa date n'est attestée que par nous.

## 4. Codeurs : décision du 14.12.2026, 23 h 20

- Proposition de Michael Philippe : utiliser nos IA comme codeurs pour démarrer, puis ouvrir aux chercheurs extérieurs.
- Option écartée : demander aux IA ce que les gens leur demandent. Ce serait leur opinion, pas des données.
- Option retenue : les IA classent les vraies questions extraites des corpus, chacune séparément. Base publiée : Gilardi, Alizadeh et Kubli, PNAS 2023 (doi 10.1073/pnas.2305016120).
- Garde-fou : un codeur humain extérieur contrôle un échantillon tiré au sort. L'accord entre IA seules ne suffit pas, car elles peuvent partager les mêmes biais.
- IA disponibles : Gemini, Perplexity, Mistral. OpenAI et DeepSeek n'ont plus de crédit depuis le 14.12.2026 au soir.

## 5. Liste des mots déclencheurs (14.12.2026, 23 h 22, avant extraction)

- Fichier : MOTS-DECLENCHEURS-v1.json, empreinte dans PLAN.sha256.
- Le filtre ne juge pas la pertinence : il fait seulement entrer les conversations qui contiennent un mot du domaine. La pertinence est jugée ensuite par les codeurs.

## 6. Extraction WildChat-1M (14.12.2026, 23 h 21 à 23 h 28)

- Script : extraction_wildchat.py. Les 14 fichiers sources sont téléchargés un par un, filtrés, puis supprimés (place disque limitée). L'empreinte SHA-256 de chaque fichier est dans wildchat-extraction.log.
- Résultat brut : 4 138 conversations retenues par le filtre. Anglais 2 716, chinois 870, allemand 486, français 42, espagnol 24, bulgare 0.
- Premier constat, sur un sondage des 5 premières en français : aucune n'est une demande de recommandation de garage (traductions, arrêt de cassation, plannings de vidange). Hypothèse à vérifier au codage : en 2023 et 2024, très peu de gens demandaient à ChatGPT de recommander un professionnel local.
- Licence : ODC-BY, textes publiables avec attribution.

## 7. Accès LMSYS-Chat-1M (14.12.2026, 23 h 35 à 23 h 42)

- Recherche d'un compte existant : aucun compte Hugging Face trouvé (Gmail connecté, Private Email Studio Pronta, Mac).
- Compte créé : StudioPronta (geo@studiopronta.com), mot de passe saisi par Michael Philippe, CAPTCHA résolu par lui.
- Licence LMSYS acceptée au nom de Studio Pronta Lab, Bulgarie, avec son accord explicite.
- Contrainte de la licence, lue avant acceptation : interdiction de distribuer, copier, héberger ou transférer le jeu de données à un tiers ; droit des auteurs d'exiger la suppression ; interdiction de chercher à identifier des personnes.
- Conséquences pour notre méthode : les textes LMSYS ne seront jamais publiés, seulement les identifiants de conversation et notre codage ; le codeur extérieur devra demander son propre accès ; le fichier local s'appelle lmsys-extrait-PRIVE.jsonl.
- Clé d'accès en lecture seule « Studio Pronta Lab - extraction LMSYS », stockée seulement sur le Mac (~/.cache/huggingface/token).

## 8. Extraction LMSYS-Chat-1M (14.12.2026, à partir de 23 h 42)

- Script : extraction_lmsys.py, même procédure que WildChat. Empreintes dans lmsys-extraction.log.

## À faire, dans cet ordre

1. Compter les vraies demandes de recommandation locale par langue et par corpus.
2. Appliquer la règle prévue (élargissement aux services locaux sous 100 messages) et la déclarer.
3. Rédiger le guide de codage à partir d'un échantillon tiré au sort (graine publiée).
4. Codage séparé par Gemini, Perplexity et Mistral, puis mesure de l'accord.
5. Contrôle par un codeur humain extérieur.
6. Dépôt daté sur Zenodo du plan, des mots déclencheurs et de ce journal.

## 9. Tri de pertinence (14.12.2026, à partir de 23 h 52)

- Extraction LMSYS terminée à 23 h 45 : 1 772 conversations (anglais 1 681, allemand 67, français 12, espagnol 9, chinois 3, bulgare 0). Total des deux corpus : 5 910 candidates.
- Consigne figée avant le tri : CONSIGNE-PERTINENCE-v1.txt (trois étiquettes : AUTO, LOCAL, NO ; en cas de doute, NO). Empreinte dans PLAN.sha256.
- Incident 1 : premier lancement avec Gemini limité à 5 jetons de sortie ; le modèle consommait ces jetons en réflexion interne et ne rendait rien. 14 messages codés « ERROR », aucun résultat utilisable. Correction : réflexion réglée au minimum, 20 jetons. Les fichiers ratés sont conservés dans essais-rates/.
- Incident 2 : Mistral répond « 402 Payment Required », crédit épuisé. Mistral ne code pas pour l'instant. Le tri part avec Gemini seul ; le second codeur IA sera lancé dès qu'un crédit sera disponible, sur les mêmes 5 910 messages, sans voir les étiquettes de Gemini.
- Conséquence déclarée : tant que le second codeur n'a pas codé, aucun chiffre de pertinence n'est définitif.

- 14.12.2026, 23 h 58 : crédit Mistral rétabli ; Mistral lancé comme second codeur sur les 5 910 messages, script tri_pertinence_mistral.py, sans accès aux étiquettes de Gemini. DeepSeek (402) et OpenAI (401, clé refusée) restent indisponibles.

## 10. Résultat du tri de pertinence (15.12.2026, 00 h 21)

- 5 910 lignes extraites, 5 824 conversations uniques (86 doublons d'identifiant retirés).
- Gemini : NO 5 810, LOCAL 3, AUTO 1, refus de répondre 10 (messages à contenu sexuel explicite, classés NO). Mistral : NO 5 815, LOCAL 6, AUTO 3.
- Accord brut 99,74 %, kappa de Cohen 0,35. Le kappa est bas parce que les cas positifs sont extrêmement rares : les deux codeurs sont d'accord sur presque tout, mais pas sur les quelques cas positifs.
- Relecture des 19 messages où au moins un codeur a dit AUTO ou LOCAL : une seule vraie demande de garage, en allemand (« où est l'atelier de service le plus proche de la marque Loncin ? »). Une demande d'itinéraire touristique (Rome, Sorrente, Capri, Positano). Les autres : tarif horaire des mécaniciens, mail de réclamation à un garage, clavier mécanique, liste d'employeurs, et un message de mécanicien qui décrit sa propre activité.
- Constat : sur deux corpus réels de plus de 1,8 million de conversations avec des IA (2023-2024), les demandes de recommandation de garage sont quasi absentes. Ce n'est pas un défaut de la méthode, c'est un résultat.
- Règle du plan applicable : moins de 100 messages par langue, donc élargissement à tous les services locaux. Le filtre actuel ne contient que des mots du domaine auto : il faut une nouvelle liste de mots déclencheurs, figée avant une nouvelle extraction.

## 11. Analyse critique du premier passage (15.12.2026, avant toute relance)

Ce qu'un relecteur peut nous reprocher, et qu'on reconnaît :

1. Filtre trop étroit. Les mots déclencheurs ne couvraient que l'automobile. Une demande « trouve-moi un bon dentiste » ne pouvait pas sortir. On a mesuré un secteur, pas l'usage local en général.
2. Filtre imprécis. Le mot « mechanic » a ramené des claviers mécaniques, « garage » des mails de réclamation. Sur 5 824 messages filtrés, 1 seul était une vraie demande de garage. La précision du filtre est quasi nulle.
3. Rappel du filtre inconnu. On ne sait pas combien de vraies demandes locales le filtre a ratées, parce qu'on n'a pas tiré d'échantillon aléatoire hors filtre. Donc on ne peut pas écrire « 1 sur 1,8 million ». On peut seulement écrire « 1 sur les 5 824 messages qui contenaient nos mots ».
4. Biais de période. WildChat-1M couvre avril 2023 à mai 2024, LMSYS 2023. À cette époque, ChatGPT n'avait pas de recherche web (la recherche arrive fin 2024). Les gens ne demandaient pas d'adresse à un outil qui ne pouvait pas en donner. Le résultat décrit 2023, pas 2026.
5. Biais de langue. Bulgare 0, espagnol 24 et 9, français 42 et 12. Nos marchés sont presque absents. Le corpus parle surtout anglais et chinois.
6. Biais de population. Les utilisateurs de WildChat et LMSYS sont des volontaires, souvent des utilisateurs avancés (Hicke et al., EMNLP 2026). Ce ne sont pas des patrons de PME ni leurs clients.
7. Codeurs. Deux IA, kappa 0,35, aucun contrôle humain encore. Gemini a refusé 10 messages (contenu sexuel), classés NO par défaut : c'est une décision de notre part, à déclarer.
8. Ce qui tient : les règles (seuil de 100, élargissement) étaient écrites et hachées avant les données. La relance est donc prévue par le plan, pas inventée après coup.

Conclusion de ce passage : résultat négatif valable pour 2023-2024, sur un secteur, en anglais surtout. Il ne permet ni de construire les profils, ni de conclure sur 2026.

## 12. Base publiée de départ (15.12.2026) — demandé par Michael : partir de statistiques datées et sourcées

Sources trouvées (à vérifier en texte intégral avant citation) :
- BrightLocal, Local Consumer Review Survey 2026, n=1 002 adultes US ; volet IA publié le 10.03.2026 sur 455 répondants. IA utilisée pour une recommandation locale : 45 % (6 % en 2025).
- Yext, Consumer Search Behaviors Report 2026, printemps 2026, n=3 848 (US 1 120, UK 600, FR 676, DE 909, IT 543). 47 % des adultes US ont utilisé une IA pour trouver un commerce local le mois précédent.
- SOCi, Local Discovery Index 2026, plus de 1 000 consommateurs US. 52 % en 2026, 9 % en 2025.
- Chatterji et al., « How People Use ChatGPT », NBER w34255, sept. 2025, 1,5 million de conversations jusqu'à juillet 2025 (catégories d'usage, pas de détail local publié dans le résumé).
- Bitkom 2026 (DE, n=930), déjà utilisé pour le pilote.
Limites déclarées : comportement déclaré, pas observé ; BrightLocal, Yext et SOCi vendent du référencement local (conflit d'intérêts) ; aucune donnée Bulgarie ; FR et DE seulement chez Yext.

## 13. Lecture des rapports (15.12.2026)
- Yext 2026 (US, mars 2026, n=1 120 ; global n=3 848, sous-groupe IA n≈1 630) : restaurants 52 %, automobile 37 % (dernier rang), écart total entre catégories 15 points. Usages : recommandation rapide 47 %, recherche avant décision 47 %, découverte et comparaison 43 %, bons plans 41 %. Pas de chiffres par pays publiés. Yext dit lui-même : résultats « directionnels ».
- SOCi 2026 (US, juillet 2026, n>1 000, pondéré âge, sexe, revenu) : 8 catégories (restaurants, santé, alimentation, carburant, auto, logement, finance…). Parcours qui commence par l'IA : santé 21 %, alimentation 19 %. Outils cherchés : ChatGPT 57 %, Gemini 51 %.
- BrightLocal 2026 (US, n=1 002 via SurveyMonkey, 455 utilisateurs IA) : ChatGPT 31 %, Google AI Mode 23 %. Aucune catégorie publiée. Dates de terrain non publiées.
- Aucun rapport ne publie les formulations réelles des questions.
Conséquences : (1) l'automobile est la catégorie la moins demandée à l'IA en 2026, notre choix initial du garage était le plus défavorable ; (2) les sondages donnent le « combien » et un classement partiel des secteurs, pas le « quoi exactement » ; (3) les catégories à retenir en priorité : restauration, santé, alimentation ; (4) les formulations réelles devront venir d'un corpus observé (Search Arena 2025) ou de notre panel.

## 14. Bulgarie et pays proches (15.12.2026)
Aucune étude trouvée sur l'usage de l'IA pour trouver un commerce local en Bulgarie, Roumanie, Grèce, Serbie ou Pologne. Ce qui existe :
- Eurostat 2025 (enquête TIC des instituts nationaux, ~330 000 personnes UE, 16-74 ans, usage sur les 3 derniers mois) : Bulgarie 22,5 %, Roumanie 17,8 %, UE 32,7 % ; hors UE Serbie 18,6 %, Turquie 17,2 %. Bulgarie 16-24 ans : 50 %. Usage privé : Bulgarie ~8,4-8,5 %, Grèce 8,9 %, Roumanie 5,2 %. Source officielle, comparable entre pays, mais pas de détail « local ».
- Alpha Research, Bulgarie, 7-14 juillet 2025, n=1 000, face à face : 44 % utilisent l'IA générative (13 % activement, 31 % occasionnellement).
- CONTRADICTION à déclarer : 22,5 % (Eurostat) contre 44 % (Alpha Research). Hypothèses : période de référence (3 derniers mois contre « utilise »), mode d'enquête, formulation. Ne pas choisir l'un sans le dire.
- StatCounter juin 2026, Bulgarie : parts des chatbots ChatGPT 82,4 %, Gemini 8,8 %, Copilot 3,2 %, Perplexity 3 %, Claude 2,5 %. Mesure de trafic, pas un sondage.
- Roumanie, PwC Voice of the Consumer 2026 (n=707 RO, 2 419 en Europe centrale et de l'Est) : plus de la moitié utilise l'IA comme première source d'information santé. Seul indice sectoriel trouvé dans la région, cohérent avec SOCi (santé en tête aux US).
Décision proposée : base Bulgarie = Eurostat (officiel) + Alpha Research (national), contradiction affichée ; secteurs = transfert des sondages US/UE de l'Ouest déclaré comme hypothèse, à vérifier par notre panel bulgare. Pas de chiffre « local IA Bulgarie » inventé.

## 15. Relecture du bulgare (15.12.2026, 00 h 36)
Liste bulgare relue (texte fourni par Michael ; auteur de la relecture à préciser pour la publication). Appliqué au brouillon v2 : formes polies (препоръчайте), définies (най-близкият…), formules complètes (къде да хапна, къде да вечерям, може ли да ме насочите), mots familiers (кръчма, закусвалня, бакалия), urgences et garde (спешно отделение, дежурна аптека), translittération latine. Corrigé : рибарник → рибарница. Retiré : сирена (ambigu), рецепта (ordonnance / recette). Liste toujours non figée.

## 16. Comptage gratuit sur Search Arena 24k (15.12.2026, 00 h 45) — aucun appel IA
Fichier : search-arena/sa24k.parquet (lmarena-ai/search-arena-24k, 24 069 conversations, 18.03-08.05.2025), SHA-256 e2277c5adf9eec39f86fac99927a2902d4ccb5406c6bc01678afc10b22382262. Script : comptage_search_arena.py, liste MOTS-DECLENCHEURS-v2-BROUILLON.
- Candidats (intention ET secteur) : 85 sur 24 069 (0,35 %). Anglais 65, allemand 9, français 5, espagnol 3, chinois 1, bulgare 0.
- Secteurs : restauration 55, santé 23, alimentation 11.
- Bulgare : 36 conversations au total, 26 venant de Bulgarie, 0 candidat. Le corpus ne peut rien dire du bulgare.
- Russe : 2 604 conversations, non couvertes par notre liste (langue hors périmètre, à décider).
- Le corpus contient déjà une annotation d'intention par ses auteurs : « Recommendation » = 2 590 conversations. Elle permet de mesurer le rappel de notre filtre sans payer de codage.

## 17. Grilles de référence (15.12.2026, 04 h 30)
Décision : chaque étude publie la grille EQUATOR de son type, remplie point par point. Étude en cours : STROBE + RECORD (Benchimol et al., PLOS Med 2015, 13 points). Codage : GRRAS. Fichier : GRILLE-STROBE-RECORD.md. Bilan au 15.12 : 9 faits, 14 partiels, 9 manquants, 3 non applicables. Bloquants : validation du filtre, contrôle humain, déclaration de notre conflit d'intérêts.
Vérification « personne en GEO » : une recherche (15.12.2026) n'a trouvé aucune étude GEO citant STROBE, RECORD ou EQUATOR. Ce n'est pas une preuve d'absence ; à revérifier avant toute affirmation publique.

## 18. PECO validé et verrouillé (15.12.2026, 04 h 40)
Validé par Michael. Fichier : PECO-SP-GEO-002-v1.0.md, en anglais (langue maîtresse). Référence citée : Morgan et al., Environment International 2018. Nouvelle règle SP-GEO : PECO verrouillé avant toute extraction. Décision langue : tous les documents de recherche en anglais ; version française pour Michael ; autres langues écrites nativement, non opposables. Ce journal sera tenu en anglais à partir de la section 19 et les sections 1-18 traduites.

## 19. Codebook and samples locked (15 Dec 2026, 04:45) — journal kept in English from here
- Free check before coding: of the 85 filter candidates, only 27 carry the dataset authors' label "Recommendation" (others: Analysis 17, Guidance 10, Creative Generation 7, ...). Filter precision is therefore uncertain and must be measured, not assumed. The authors' "Recommendation" label covers all recommendations (products, books, software), not only local businesses: it is a recall pool, not a gold standard.
- Locked: CODEBOOK-SP-GEO-002-v1.0.md (eligibility LOCAL / NOT_LOCAL / UNSURE; sector, wording, conditions, language, quote ≤ 15 words), tirage_sp_geo_002.py, echantillons-sp-geo-002.json (seed 20261215: A = 85 candidates, B = 300 of 2 563 uncaught "Recommendation", C = 1 000 random; A∩C = 5), keyword list v2 frozen as used.
- Statistics fixed in advance: Wilson 95 % CI; agreement as raw %, Cohen's kappa and Gwet's AC1; GRRAS reporting.

## 20. External review and amendment v1.1 (15 Dec 2026, 05:20)
An external methodological review (text supplied by Michael; reviewer identity to be recorded before publication) raised: (1) exposure and O1 overlapped, because "CONVERSATIONAL" included a stated condition; (2) C3 confounds period with platform, population and collection; plus unit of analysis, recall reference, pairwise and multi-label agreement, false AI agreement, C1 languages, period alignment, LOCAL boundary.
All points accepted. PECO v1.1 and CODEBOOK v1.1 written and locked. State at amendment: Mistral eligibility counts seen (65 LOCAL / 1 297 NOT_LOCAL / 3 UNSURE of 1 365); no FORMAT or CONDITIONS result read; Qwen coding in progress (eligibility definition unchanged, so it continues). Step 2 will be re-run on LOCAL cases with the v1.1 prompt. New samples: H1 (150, seed 20261217) in echantillons-sp-geo-002-addendum-v1.1.json; H2 drawn after AI coding ends (seed 20261218). Sample-size note: A∪B∪C = 1 365 unique conversations, not 1 380 (overlaps).

## 21. Review provenance corrected (15 Dec 2026, 05:18)
The review in section 20 was written by Michael Philippe (study owner) with the AI assistant Perplexity. It is therefore an internal, AI-assisted review, not an independent external one. Wording corrected in PECO v1.1 and CODEBOOK v1.1 (text of the amendments unchanged; files re-hashed). An independent external review (a researcher outside Studio Pronta) remains required before publication.

## 22. SP-GEO-002 · LMSYS-Chat-1M
14–15 décembre 2026, heure de Sofia. Un script de tri a transmis aux API de Google Gemini et de Mistral des extraits de 1 772 conversations LMSYS-Chat-1M.
15 décembre 2026. Studio Pronta a constaté ces envois et exclu LMSYS et ses résultats du protocole de travail SP-GEO-002.

## 23. CRediT and GDPR working document v0.2 (15 Dec 2026, 17:37)
Revised from v0.1 after hostile review (12 points). Controller: Soul & Power (trade name Studio Pronta). Files in credit-rgpd/, hashed. English reference version still to produce.

## 24. SP-GEO-003 language plan (15 Dec 2026, 17:43)
Decision (Michael): the SP-GEO-003 panel includes English as a control language, besides Bulgarian and French. Reason: panel answers are elicited, corpus requests are natural; only a language present in both (English) can measure the elicitation gap. German, Spanish and Chinese optional (corpus counts 9, 3, 1); Russian undecided. To be written into PECO-SP-GEO-003 before any collection. Pre-test: 3 participants (BG, FR, EN). Document credit-rgpd v0.2 updated and re-hashed.

## 25. Information de LMSYS · 15 décembre 2026
15 décembre 2026 à 18 h 32, heure de Sofia. Message envoyé depuis geo@studiopronta.com à contact@lmsys.org.

### 15 décembre 2026 · SP-GEO-002 · Proposition de qualification SP-STD-003 v0.1
Aperçu fictif 3.2 uniquement, grille verrouillée inchangée. Trois exemples corrigés, vingt items de qualification, puis cinquante conversations si au moins dix-sept réponses exactes. Seuil pilote défini avant le codage humain réel. Sous tirage binaire uniforme indépendant, P(X≥17 sur 20) = 1351/1048576, contre 56/1024 pour 8 sur 10. À probabilité individuelle constante de réussite de 0,80, seuls 41,1 % passent 17/20. Mesurer les abandons, durées et erreurs par classe et langue. Les 35 minutes annoncées sont une estimation. Avant ouverture, faire vérifier séparément la clé inédite par deux lecteurs, éprouver le seuil et documenter la décision. Les réponses d’entraînement et de qualification restent hors analyse des conversations. Les recommandations entre proches sont à décrire comme recrutement de convenance. Éviter les binômes de proches pour la double lecture.

15.12.2026 · SP-GEO-002 · Pilote H1-01. Prétest initial 14/20 et 12/20, accord 10/20. Prétest simplifié avec les mêmes relecteurs, 20/20 chacun et accord 20/20, dix Oui et dix Non. Questions et consignes modifiées. La série simple vérifie la compréhension élémentaire. Le pilote utilise ces 20 items dans un ordre aléatoire avec seuil 17/20. Les relecteurs déjà exposés ne constituent pas une évaluation indépendante de la qualification. Aucun avis de prétest intégré aux 50 décisions du pilote. Profession SEO déclarée admise, lien avec Studio Pronta bloquant. Revoir avant extension.
15.12.2026 · SP-GEO-002 H1 · Affectation pilote modifiée avant toute réponse. H1-01 en anglais uniquement. 76/150 marqués anglais seul par Search Arena, 75 reconnus anglais par Apple NaturalLanguage sur le texte complet et chaque tour utilisateur. 25 maintenus et 25 suivants dans l’ordre aléatoire initial échangés avec les autres lots. 50 conversations, 63 messages, dont 5 conversations à plusieurs tours. Aucune traduction. Conservation des 150 identifiants et contenus. Ne pas extrapoler H1-01 aux autres langues. Vérifier les compétences linguistiques avant attribution des autres lots. Plan et vérifications privés sous v2/lang35.

### 2026-12-15 · SP-GEO-002 · Pilote ES-01
Parcours espagnol isolé, 3 exemples guidés, 20 items fictifs nouveaux, seuil pilote 17/20. Clé et équivalence linguistique à vérifier avant analyse confirmatoire. Six cas H1 espagnols réservés (ne pas les réattribuer comme nouvelles observations H1) et quatre autres hors H1 tirés avec graine 20261215 parmi les six complémentaires du tirage de double lecture. Sept sur dix figurent déjà dans les 320. Aucun ajout aux dénominateurs. Filtre langue Search Arena + Apple NL sur chaque tour et filtre de motifs de contact, sans garantie d'anonymat. Plan privé v2/español/plan.json, ordre distinct prévu pour le prochain lecteur. Export ES séparé. Dix cas communs exploratoires, aucun calcul d'accord avant deux lectures humaines indépendantes. H1-01 inchangé. Contrôle public limité à l'écran d'inscription de ES-01, sans inscription ni envoi. Le chargement technique ne vaut pas ouverture par la participante.
