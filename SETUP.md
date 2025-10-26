# Coursera Platform MVP - Guide de Setup

## Prérequis

- Docker & Docker Compose installés
- Compte Supabase (gratuit)
- Node.js 18+ et npm
- Python 3.11+

## Étape 1: Configuration Supabase

### 1. Créer un projet Supabase

1. Aller sur https://supabase.com
2. Créer un compte ou se connecter
3. Créer un nouveau projet
4. Noter l'URL du projet et les clés API

### 2. Exécuter les migrations

1. Aller dans le SQL Editor de Supabase
2. Copier le contenu de `supabase/migrations/001_initial_schema.sql`
3. Exécuter la migration

### 3. Configurer les buckets de storage

Dans l'interface Supabase:

1. Aller dans Storage
2. Créer deux buckets:
   - `course-videos` (public: false)
   - `course-resources` (public: false)

## Étape 2: Configuration Backend

### 1. Configurer les variables d'environnement

```bash
cd backend
cp .env.example .env
```

Éditer `.env` et remplir:

```env
SUPABASE_URL=https://votre-projet.supabase.co
SUPABASE_KEY=votre-anon-key
SUPABASE_SERVICE_KEY=votre-service-key

# Générer une clé de chiffrement:
# python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
ENCRYPTION_KEY=votre-clé-générée

# Générer une clé secrète JWT (random string)
SECRET_KEY=votre-secret-key

REDIS_URL=redis://redis:6379/0
CORS_ORIGINS=http://localhost:3000,http://localhost:3001

ENVIRONMENT=development
DEBUG=True
```

### 2. Installer les dépendances Python

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Étape 3: Configuration Frontend

### 1. Installer les dépendances

```bash
cd frontend
npm install
```

### 2. Configurer les variables d'environnement

Créer `frontend/.env.local`:

```env
NEXT_PUBLIC_SUPABASE_URL=https://votre-projet.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=votre-anon-key
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Étape 4: Lancer l'application

### Option 1: Docker Compose (recommandé)

```bash
# À la racine du projet
docker-compose up -d
```

### Option 2: Manuel

Terminal 1 - Backend:
```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Terminal 2 - Celery Worker:
```bash
cd backend
celery -A celery_app worker --loglevel=info
```

Terminal 3 - Frontend:
```bash
cd frontend
npm run dev
```

## Étape 5: Vérification

1. Backend API: http://localhost:8000
2. API Docs: http://localhost:8000/docs
3. Frontend: http://localhost:3000

## Utilisation

### 1. Obtenir son token CAUTH

1. Se connecter sur https://www.coursera.org
2. Ouvrir les outils développeur (F12)
3. Onglet Network
4. Faire une requête quelconque sur Coursera
5. Chercher dans les headers de la requête le Cookie
6. Copier la valeur de `CAUTH=...`

### 2. Configurer son compte

1. Aller sur http://localhost:3000
2. Cliquer sur "Sign in" et se créer un compte
3. Aller dans "Setup CAUTH"
4. Coller le token CAUTH
5. Cliquer sur "Validate Token" puis "Save Token"

### 3. Scraper un cours

1. Aller dans "My Courses"
2. Voir la liste de vos cours Coursera
3. Cliquer sur "Scrape Course" pour un cours
4. Suivre la progression dans "Scraping Jobs"
5. Consulter les résultats dans "Library"

## Développement

### Lancer les tests

```bash
# Backend
cd backend
pytest

# Frontend
cd frontend
npm test
```

### Format du code

```bash
# Backend
cd backend
make format

# Frontend
cd frontend
npm run lint
```

## Dépannage

### Erreur de connexion Supabase

Vérifier que:
- Les variables d'environnement sont correctement configurées
- Les URLs dans `.env` et `.env.local` sont identiques
- Les clés API sont valides

### Erreur Celery

Vérifier que:
- Redis est en cours d'exécution
- `REDIS_URL` est correctement configuré
- Le worker Celery est démarré

### CAUTH token invalide

Le token CAUTH expire. Il faut:
1. Se reconnecter sur Coursera
2. Récupérer le nouveau token
3. Le mettre à jour dans la plateforme

## Support

Pour toute question ou problème, ouvrir une issue sur le repository.
