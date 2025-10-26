# Backend - Coursera Platform

## Installation

### 1. Créer l'environnement virtuel

```powershell
python -m venv venv
```

### 2. Activer l'environnement virtuel

```powershell
.\venv\Scripts\activate
```

### 3. Installer les dépendances

```powershell
pip install -r requirements.txt
```

Ou utilisez le script automatique:

```powershell
.\install.bat
```

## Configuration

Créez un fichier `.env` avec:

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

Générer ENCRYPTION_KEY:
```powershell
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

## Démarrer l'application

### Option 1: Scripts Windows (.bat)

**Backend FastAPI:**
```powershell
.\start_backend.bat
```

**Celery Worker:**
```powershell
.\start_celery.bat
```

### Option 2: Commandes manuelles

**Backend FastAPI:**
```powershell
.\venv\Scripts\activate
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Celery Worker:**
```powershell
.\venv\Scripts\activate
python -m celery -A tasks.celery_app worker --loglevel=info
```

## Prérequis: Redis

Celery nécessite Redis. Deux options:

### Option 1: Docker (recommandé)

```powershell
docker run -d -p 6379:6379 redis:7-alpine
```

### Option 2: WSL2

Si vous avez WSL2, installez Redis dans WSL:

```bash
sudo apt update
sudo apt install redis-server
redis-server
```

## Tests

```powershell
.\venv\Scripts\activate
pytest
```

## API Documentation

Une fois le backend démarré:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
