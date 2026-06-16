#!/bin/bash
set -e

echo "🚀 Démarrage du déploiement manuel de ai-service..."

# 1. Vérification de l'environnement local
if ! command -v docker &> /dev/null; then
    echo "❌ Erreur : Docker n'est pas installé."
    exit 1
fi

# 2. Build de l'image de production
echo "📦 Build de l'image Docker de production..."
docker build -f Dockerfile.production -t smart-collect/ai-service:latest .

echo "✅ Build réussi avec succès !"
echo "⚠️  Pour finaliser, l'image doit être poussée vers le registry Render ou votre hub privé."