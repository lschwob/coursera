# Guide d'Installation - Windows

## Étape 1: Installer les dépendances Backend

Ouvrez PowerShell dans le dossier `backend` et exécutez:

```powershell
.\install.bat
```

Ou manuellement:

```powershell
# Créer l'environnement virtuel
python -m venv venv

# Activer l'environnement
.\venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt
```

## Étape 2: Installer les dépendances Frontend

Dans le dossier `frontend`:

```powershell
npm install
```

## Étape 3: Configuration

### Backend (.env)

Créez `backend/.env` avec ce contenu:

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

**Générer ENCRYPTION_KEY:**
```powershell
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

### Frontend (.env.local)

Créez `frontend/.env.local`:

```env
NEXT_PUBLIC_SUPABASE_URL=https://votre-projet.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=votre-anon-key
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Étape 4: Lancer l'application

### Option A: Scripts automatiques (recommandé)

**Terminal 1 - Backend:**
```powershell
cd backend
.\start_backend.bat
```

**Terminal 2 - Celery:**
```powershell
cd backend
.\start_celery.bat
```

**Terminal 3 - Frontend:**
```powershell
cd frontend
npm run dev
```

### Option B: Commandes manuelles

**Terminal 1 - Backend:**
```powershell
cd backend
.\venv\Scripts\activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Celery:**
```powershell
cd backend
.\venv\Scripts\activate
celery -A tasks.celery_app worker --loglevel=info
```

**Terminal 3 - Frontend:**
```powershell
cd frontend
npm run dev
```

## Étape 5: Installer Redis (pour Celery)

Redis est nécessaire pour que Celery fonctionne. Deux options:

### Option A: Docker (recommandé)

Installez Docker Desktop, puis:

```powershell
docker run -d -p 6379:6379 redis:7-alpine
```

### Option B: WSL2

Si vous avez WSL2, installez Redis dans WSL:

```bash
sudo apt update
sudo apt install redis-server
redis-server
```

## Vérification

1. Backend: http://localhost:8000
2. API Docs: http://localhost:8000/docs
3. Frontend: http://localhost:3000

Si tout fonctionne, vous verrez l'interface de la plateforme!
