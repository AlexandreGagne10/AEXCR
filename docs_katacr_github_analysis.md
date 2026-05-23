# Analyse KataCR + écosystème `smlbiobot/*` (mise à jour 2026-05-23)

## Repos demandés

- `wty-yy/KataCR` — https://github.com/wty-yy/KataCR
- `smlbiobot/cr` — https://github.com/smlbiobot/cr
- `smlbiobot/cr-assets-png` — https://github.com/smlbiobot/cr-assets-png
- `smlbiobot/cr-csv` — https://github.com/smlbiobot/cr-csv
- `smlbiobot/cr-cardgen` — https://github.com/smlbiobot/cr-cardgen
- `smlbiobot/cr-fankit-official` — https://github.com/smlbiobot/cr-fankit-official

## Points clés extraits

### 1) KataCR (projet IA gameplay)
- Positionnement: “A non-embedded AI for Clash Royale based on RL and CV.”
- Popularité observée: ~435 stars, ~62 forks (snapshot du 2026-05-23).
- Activité historique visible: 261 commits sur la branche `master`.
- Le README (chinois/anglais) mentionne explicitement des contraintes Linux pour la partie décision/inférence:
  - dépendance au flux vidéo mobile via V4L2,
  - limitation JAX GPU sous Windows.

### 2) `smlbiobot/cr` (repo “hub”)
- Positionnement: dépôt principal “Clash Royale: data and cards”.
- ~175 stars, ~64 forks, 93 commits.
- README indique que ce repo a été segmenté en sous-repos dédiés:
  - assets PNG,
  - CSV,
  - card generation,
  - mirror fan kit officiel.

### 3) Repos satellites `smlbiobot/*`
- `cr-assets-png`: assets images extraits APK (~41 stars, 2 commits).
- `cr-csv`: CSV du jeu (~32 stars, 98 commits).
- `cr-cardgen`: scripts de génération d’images de cartes (~18 stars, 74 commits).
- `cr-fankit-official`: miroir fan kit officiel (~4 stars, 4 commits), synchronisé depuis Dropbox.

## Implications pour votre objectif (Windows 11 + BlueStacks + entraînement nouveau modèle)

### A. Exécution IA “temps réel” sur Windows 11 + BlueStacks
- Risque majeur: l’implémentation KataCR originale est orientée Linux (capture/stream + stack GPU).
- Stratégie recommandée:
  1. **Séparer capture et décision**:
     - capture sous Windows/BlueStacks (ADB/screenshot/stream),
     - inférence politique sur Linux (local dual-boot, WSL2 GPU avancé, ou serveur distant).
  2. **RPC local** (gRPC/HTTP) entre processus capture Windows et moteur décision Linux.
  3. **Fallback 100% Windows** pour R&D rapide: remplacer JAX policy par backend PyTorch ONNX/TensorRT (si possible selon architecture modèle).

### B. Entraînement d’un nouveau modèle (“KataCR 2.6 hog rider”)
- Données:
  - `cr-csv` pour métadonnées cartes/statistiques,
  - `cr-assets-png` et `cr-fankit-official` pour enrichissement visuel/symbolique,
  - `cr-cardgen` pour génération de variantes synthétiques.
- Pipeline conseillé:
  1. générer/curer dataset orienté “hog rider states” (main, cycle, counter windows),
  2. entraîner détecteur visuel spécialisé (classes/états utiles décision),
  3. fine-tuner policy offline RL imitation + self-play contraint,
  4. benchmark E2E avec latence cible (ex: <150ms action).

## Plan d’intégration dans ce repo local (`/workspace/AEXCR`)

1. Ajouter un module d’adaptation capture BlueStacks (Windows) basé sur `src/capture/adb_controller.py`.
2. Ajouter une couche config runtime Windows/Linux dans `src/config/settings.py`.
3. Ajouter un script de préparation de dataset depuis `resources/cr-csv-master/assets/csv_logic`.
4. Ajouter une spec d’expérience “hog rider v2.6” (features, reward shaping, protocol d’éval).

## Limites
- Les métriques stars/forks/commits sont des snapshots web (2026-05-23) et peuvent évoluer.
- Aucune validation d’exécution BlueStacks n’a été faite dans ce document (analyse seulement).
