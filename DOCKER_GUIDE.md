# Guide Docker Compose

## Démarrage avec Docker Compose

C'est la méthode la plus simple pour démarrer toute l'application!

### Prérequis

- Docker Desktop installé et en cours d'exécution
- Fichier `.env` configuré dans `backend/`

### Lancer l'application

```powershell
# Tous les services en une commande
docker-compose up

# Ou en arrière-plan
docker-compose up -d
```

### Services démarrés

- ✅ **Redis** (port 6379) - Broker pour Celery
- ✅ **Backend** (port 8000) - API FastAPI
- ✅ **Celery Worker** - Tâches de scraping
- ✅ **Celery Beat** - Planificateur (optionnel)

### Arrêter l'application

```powershell
docker-compose down
```

### Voir les logs

```powershell
# Tous les services
docker-compose logs -f

# Un service spécifique
docker-compose logs -f backend
docker-compose logs -f celery-worker
```

### Reconstruire les images

Si vous modifiez le Dockerfile:

```powershell
docker-compose up --build
```

### Accéder à l'application

- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Frontend: http://localhost:3000 (à lancer séparément)

## Frontend (séparé)

Le frontend doit être lancé séparément car Next.js a besoin d'un hot-reload local:

```powershell
cd frontend
npm install
npm run dev
```

## Vérification

```powershell
# Vérifier que les containers tournent
docker-compose ps

# Vérifier les logs d'un service
docker-compose logs backend
```

## Problèmes courants

### Redis ne démarre pas
```powershell
docker-compose down
docker-compose up redis
```

### Backend ne démarre pas
Vérifier le fichier `.env`:
```powershell
type backend\.env
```

### Container en erreur
Voir les logs:
```powershell
docker-compose logs -f backend
```

### Redémarrer un service
```powershell
docker-compose restart backend
docker-compose restart celery-worker
```

## Nettoyage

Supprimer tous les containers et volumes:
```powershell
docker-compose down -v
```

## Commandes utiles

```powershell
# Voir l'état des services
docker-compose ps

# Accéder au shell d'un container
docker-compose exec backend bash

# Recharger les changements
docker-compose up --build

# Arrêter et supprimer
docker-compose down -v
```
