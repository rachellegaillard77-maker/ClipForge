# ClipForge

ClipForge transforme une longue vidéo YouTube en plusieurs clips TikTok verticaux
avec transcription, sous-titres animés et recadrage automatique sur les visages.

## Prérequis

- Docker Desktop
- Une clé API Anthropic

## Démarrage avec Docker

```bash
docker build -t clipforge .
docker run --rm -p 127.0.0.1:8000:8000 \
  -e ANTHROPIC_API_KEY=votre_cle \
  clipforge
```

Ouvrez ensuite http://localhost:8000.

## Déploiement sur Render

1. Importez ce dépôt dans Render avec **New > Blueprint**.
2. Sélectionnez le fichier `render.yaml`.
3. Ajoutez votre clé Anthropic dans `ANTHROPIC_API_KEY`.
4. Lancez le déploiement. Render donnera une URL publique HTTPS.

Pour changer le modèle ou la taille du modèle Whisper :

```bash
docker run --rm -p 127.0.0.1:8000:8000 \
  -e ANTHROPIC_API_KEY=votre_cle \
  -e CLAUDE_MODEL=claude-sonnet-4-5 \
  -e WHISPER_MODEL=small \
  clipforge
```

## Démarrage local

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ffmpeg -version
ANTHROPIC_API_KEY=votre_cle uvicorn app:app --reload
```

## Utilisation

1. Collez une URL YouTube commençant par `https://`.
2. Choisissez le nombre de clips et leur durée cible.
3. Lancez la création et attendez le rendu.
4. Téléchargez chaque clip depuis la grille de résultats.

## Sécurité et droits

- Utilisez vos propres vidéos ou celles dont vous avez l'autorisation.
- Ne rendez pas cette instance locale accessible publiquement sans authentification.
- Les téléchargements sont limités à deux heures et aux vidéos non en direct.
