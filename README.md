# Coursera Platform MVP

Plateforme complète d'intégration Coursera avec scraping automatisé des contenus (vidéos, sous-titres, notebooks, quizzes).

## Architecture

- **Backend**: FastAPI avec Celery pour jobs asynchrones
- **Frontend**: Next.js 14 avec TypeScript et TailwindCSS
- **Database**: Supabase (PostgreSQL + Storage + Auth)
- **Queue**: Redis + Celery workers

## Fonctionnalités

- Authentification avec token CAUTH Coursera
- Scraping automatique des cours Coursera
- Téléchargement vidéos, sous-titres, notebooks
- Parsing et extraction de quiz
- Stockage cloud sur Supabase Storage
- Monitoring temps réel des jobs de scraping

## Setup

### Prérequis

- Docker & Docker Compose
- Supabase account (clés API)
- Node.js 18+
- Python 3.11+

### Installation

1. Cloner le repository
2. Configurer les variables d'environnement (voir `.env.example`)
3. Démarrer les services:

```bash
# Backend avec Docker Compose
docker-compose up -d

# Frontend
cd frontend
npm install
npm run dev
```

### Configuration Supabase

1. Créer un projet sur [Supabase](https://supabase.com)
2. Exécuter les migrations SQL dans `supabase/migrations/`
3. Configurer les buckets de storage:
   - `course-videos`
   - `course-resources`

### Variables d'environnement

Voir `backend/.env.example` et `frontend/.env.example` pour les variables requises.

## Documentation API

Une fois le backend démarré, accéder à:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Guide Utilisateur

### Obtenir son token CAUTH

1. Se connecter sur https://www.coursera.org
2. Ouvrir les outils développeur (F12)
3. Onglet Network
4. Faire une requête à n'importe quel endpoint Coursera
5. Trouver le header `Cookie` qui contient `CAUTH=<votre-token>`
6. Copier uniquement la valeur du token

### Utilisation

1. Se connecter à la plateforme
2. Aller dans `/cauth-setup` pour entrer et valider votre CAUTH
3. Naviguer vers `/courses` pour voir vos cours Coursera
4. Sélectionner un cours et cliquer sur "Scraper"
5. Suivre la progression dans `/scraping`
6. Consulter les contenus dans `/library`

## Développement

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### Celery Worker

```bash
celery -A celery_app worker --loglevel=info
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## Tests

```bash
# Backend
cd backend
pytest

# Frontend
cd frontend
npm test
```

## Licence

MIT
