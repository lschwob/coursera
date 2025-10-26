# Quick Start Guide

## Installation Rapide

### 1. Prérequis

- Node.js 18+
- Python 3.11+
- Docker & Docker Compose
- Compte Supabase (gratuit)

### 2. Configuration Supabase

1. Créer un projet sur https://supabase.com
2. Exécuter le SQL de `supabase/migrations/001_initial_schema.sql` dans le SQL Editor
3. Créer les buckets dans Storage:
   - `course-videos`
   - `course-resources`

### 3. Setup Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Copier `.env.example` vers `.env` et configurer:

```env
SUPABASE_URL=https://votre-projet.supabase.co
SUPABASE_KEY=your-anon-key
SUPABASE_SERVICE_KEY=your-service-key

# Générer avec: python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
ENCRYPTION_KEY=your-encryption-key
SECRET_KEY=your-secret-key

REDIS_URL=redis://localhost:6379/0
CORS_ORIGINS=http://localhost:3000
```

### 4. Setup Frontend

```bash
cd frontend
npm install
```

Créer `frontend/.env.local`:

```env
NEXT_PUBLIC_SUPABASE_URL=https://votre-projet.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=your-anon-key
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### 5. Lancer l'application

Terminal 1 - Backend:
```bash
cd backend
uvicorn main:app --reload
```

Terminal 2 - Celery:
```bash
cd backend
celery -A celery_app worker --loglevel=info
```

Terminal 3 - Frontend:
```bash
cd frontend
npm run dev
```

Ou avec Docker:
```bash
docker-compose up -d
```

## Premiers Pas

1. Accéder à http://localhost:3000
2. Créer un compte
3. Aller dans "Setup CAUTH" et entrer votre token Coursera
4. Cliquer sur "Validate Token" puis "Save Token"
5. Aller dans "Courses" pour voir vos cours
6. Cliquer sur "Scrape Course" pour télécharger le contenu
7. Suivre la progression dans "Scraping"
8. Consulter les résultats dans "Library"

## Obtenir le Token CAUTH

1. Se connecter sur https://www.coursera.org
2. F12 → Network
3. Surfer sur Coursera
4. Trouver une requête avec Cookie: CAUTH=valeur
5. Copier la valeur après CAUTH=
