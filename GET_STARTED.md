# Guide de Démarrage Rapide - Coursera Platform

## Étape 1: Démarrer Redis

**Terminal 1 - Démarrer Redis:**
```powershell
cd backend
.\start_redis.bat
```

Ou manuellement:
```powershell
docker run -d -p 6379:6379 --name coursera-redis redis:7-alpine
```

Vérifier que Redis fonctionne:
```powershell
docker ps | findstr redis
```

## Étape 2: Configurer Supabase

1. Créer un projet sur https://supabase.com
2. Exécuter le SQL de `supabase/migrations/001_initial_schema.sql` dans le SQL Editor
3. Créer les buckets de storage: `course-videos` et `course-resources`

## Étape 3: Configurer le fichier .env

Dans `backend/`, créez `.env` (ou utilisez `create_env.bat`):
```env
SUPABASE_URL=https://votre-projet.supabase.co
SUPABASE_KEY=votre-anon-key
SUPABASE_SERVICE_KEY=votre-service-key
ENCRYPTION_KEY=votre-clé-générée
SECRET_KEY=votre-secret-key
REDIS_URL=redis://localhost:6379/0
CORS_ORIGINS=http://localhost:3000
ENVIRONMENT=development
DEBUG=True
```

## Étape 4: Lancer les services

**Terminal 1 - Backend FastAPI:**
```powershell
cd backend
.\start_backend.bat
```

**Terminal 2 - Celery Worker:**
```powershell
cd backend
.\start_celery.bat
```

**Terminal 3 - Frontend:**
```powershell
cd frontend
npm install
npm run dev
```

## Étape 5: Accéder à l'application

- Frontend: http://localhost:3000
- API Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs

## En cas de problème

### Redis ne démarre pas
- Vérifier que Docker Desktop est lancé
- `docker run -d -p 6379:6379 --name coursera-redis redis:7-alpine`

### Celery ne démarre pas
- Vérifier que Redis est en cours d'exécution: `docker ps`
- Vérifier que le fichier `.env` existe et est correctement configuré

### Backend ne démarre pas
- Vérifier que le fichier `.env` existe
- Vérifier les clés Supabase

## Mode sans Redis (Développement seulement)

Si vous ne pouvez pas utiliser Redis, voir `NO_REDIS_MODE.md` pour un mode simplifié sans Celery.
