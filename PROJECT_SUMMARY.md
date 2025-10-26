# Coursera Platform MVP - Résumé du Projet

## Vue d'Ensemble

Plateforme complète d'intégration Coursera permettant de scraper, télécharger et gérer le contenu des cours Coursera (vidéos, sous-titres, notebooks, quizzes).

## Fonctionnalités Implémentées

### ✅ Authentification & Sécurité
- Authentification Supabase Auth
- Validation automatique des tokens CAUTH Coursera
- Chiffrement AES-256 des tokens CAUTH en base
- Row Level Security (RLS) sur toutes les tables
- Validation des tokens avant chaque opération de scraping

### ✅ Backend FastAPI
- API REST avec FastAPI
- Endpoints pour auth, scraping, courses
- Configuration via variables d'environnement
- Documentation automatique (Swagger/ReDoc)

### ✅ Scraping Coursera
- Service custom de scraping (pas de dépendance externe)
- Récupération de la liste des cours de l'utilisateur
- Téléchargement automatique des vidéos
- Extraction des sous-titres multilingues
- Téléchargement des notebooks Jupyter
- Parsing et extraction des quiz et examens
- Gestion des métadonnées complètes

### ✅ Jobs Asynchrones (Celery)
- Configuration Celery + Redis
- Tasks asynchrones pour le scraping
- Suivi de progression en temps réel
- Historique des jobs
- Annulation de jobs en cours

### ✅ Stockage Cloud (Supabase Storage)
- Upload automatique vers Supabase Storage
- Buckets organisés: videos, resources
- URLs signées avec expiration
- Gestion des permissions

### ✅ Frontend Next.js
- Interface moderne avec TailwindCSS
- Authentification intégrée
- Pages:
  - Dashboard
  - Setup CAUTH
  - Liste des cours
  - Monitoring scraping
  - Bibliothèque de contenu
- React Query pour le cache API
- Zustand pour le state management

### ✅ Base de Données
- Schéma PostgreSQL complet
- Tables: users, cauth_tokens, courses, videos, subtitles, quizzes, scrape_jobs
- Index optimisés
- Triggers pour updated_at
- Migrations SQL

### ✅ Tests
- Tests unitaires backend (pytest)
- Tests frontend (Jest)
- Configuration CI/CD (GitHub Actions)

## Architecture Technique

### Stack Backend
- FastAPI pour l'API
- Celery pour les tâches asynchrones
- Redis comme broker
- Supabase (PostgreSQL + Storage)
- Cryptography pour le chiffrement

### Stack Frontend
- Next.js 14 avec App Router
- TypeScript strict mode
- TailwindCSS pour le styling
- React Query pour les données serveur
- Zustand pour le state client
- Supabase Auth helpers

### Infrastructure
- Docker Compose pour développement local
- Déploiement: Vercel (frontend) + Railway/Render (backend)
- GitHub Actions pour CI/CD

## Fichiers Clés

### Backend
- `backend/main.py` - Point d'entrée FastAPI
- `backend/config.py` - Configuration
- `backend/routers/` - Endpoints API
- `backend/services/` - Logique métier
- `backend/tasks/scrape_tasks.py` - Task Celery de scraping

### Frontend
- `frontend/app/` - Pages Next.js
- `frontend/components/` - Composants React
- `frontend/lib/` - Utilitaires
- `frontend/app/cauth-setup/page.tsx` - Interface CAUTH
- `frontend/app/scraping/page.tsx` - Monitoring

### Base de Données
- `supabase/migrations/001_initial_schema.sql` - Schéma complet
- Tables avec RLS activé

## Comment Utiliser

### 1. Configuration Initiale
```bash
# Voir SETUP.md pour les détails
# 1. Créer projet Supabase
# 2. Exécuter migrations SQL
# 3. Créer buckets de storage
# 4. Configurer .env backend et frontend
```

### 2. Démarrer l'Application
```bash
# Backend
cd backend
uvicorn main:app --reload

# Celery
celery -A celery_app worker --loglevel=info

# Frontend
cd frontend
npm run dev
```

### 3. Workflow Utilisateur
1. Se connecter sur la plateforme
2. Aller dans "Setup CAUTH" et entrer son token
3. Naviguer vers "Courses" pour voir ses cours
4. Cliquer sur "Scrape Course" pour télécharger
5. Suivre la progression dans "Scraping"
6. Consulter le contenu dans "Library"

## Documentation

- **README.md** - Vue d'ensemble du projet
- **SETUP.md** - Guide d'installation détaillé
- **QUICKSTART.md** - Démarrage rapide
- **ARCHITECTURE.md** - Documentation technique complète
- **CONTRIBUTING.md** - Guide de contribution

## Prochaines Étapes Possibles

1. WebSockets pour updates temps réel
2. Compression vidéo automatique
3. Conversion HLS/DASH pour streaming
4. Génération de thumbnails
5. Recherche full-text dans la library
6. Partage de cours entre utilisateurs
7. Export PDF des quizzes
8. Intégration modèle IA pour suggestions

## Notes Importantes

- Le token CAUTH Coursera expire périodiquement
- Téléchargement de gros volumes peut être long
- Respecter les limites de taux de Coursera
- Stockage Supabase: 1GB gratuit, puis payant

## Support

Pour toute question ou problème:
- Consulter la documentation
- Ouvrir une issue sur GitHub
- Contacter le développeur principal
