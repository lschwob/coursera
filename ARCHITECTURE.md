# Architecture du Projet

## Vue d'Ensemble

Le projet est organisé en architecture monorepo avec séparation Backend/Frontend.

```
CourseraPlatform/
├── backend/          # API FastAPI + Celery
├── frontend/         # Application Next.js
├── supabase/         # Migrations SQL
├── docker-compose.yml
└── README.md
```

## Backend

### Structure

```
backend/
├── main.py                    # Point d'entrée FastAPI
├── config.py                  # Configuration (settings)
├── requirements.txt           # Dépendances Python
├── Dockerfile                 # Image Docker
├── routers/                   # Endpoints API
│   ├── auth.py               # Authentification
│   ├── scraping.py           # Jobs de scraping
│   └── courses.py            # Gestion des cours
├── services/                  # Logique métier
│   ├── supabase_client.py    # Client Supabase
│   ├── coursera_auth.py      # Authentification Coursera
│   ├── coursera_scraper.py   # Scraping de contenu
│   ├── quiz_parser.py        # Parsing des quiz
│   └── storage_service.py    # Upload vers Supabase Storage
├── tasks/                     # Celery tasks
│   ├── celery_app.py        # Configuration Celery
│   └── scrape_tasks.py       # Tasks de scraping
└── tests/                     # Tests unitaires
    ├── test_auth.py
    └── test_scraper.py
```

### Technologies

- **FastAPI**: Framework web moderne et performant
- **Celery**: Tâches asynchrones
- **Redis**: Broker de messages et cache
- **Supabase**: Base de données PostgreSQL + Storage
- **Cryptography**: Chiffrement des tokens CAUTH

### Flux de Données

```
1. User soumet CAUTH → Validation → Stockage chiffré
2. User sélectionne cours → Job Celery créé
3. Celery Worker:
   - Récupère CAUTH déchiffré
   - Scrape le contenu Coursera
   - Parse vidéos, sous-titres, quiz
   - Upload vers Supabase Storage
   - Met à jour la base de données
4. User consulte le contenu dans /library
```

## Frontend

### Structure

```
frontend/
├── app/                       # Pages Next.js (App Router)
│   ├── layout.tsx            # Layout principal
│   ├── page.tsx              # Page d'accueil
│   ├── providers.tsx         # Providers React Query
│   ├── login/               # Authentification
│   ├── dashboard/           # Tableau de bord
│   ├── cauth-setup/         # Configuration CAUTH
│   ├── courses/             # Liste des cours
│   ├── scraping/            # Monitoring des jobs
│   └── library/             # Bibliothèque de contenu
├── lib/                      # Utilitaires
│   ├── supabase.ts         # Client Supabase
│   └── api.ts              # Appels API backend
└── components/              # Composants réutilisables (à créer)
```

### Technologies

- **Next.js 14**: Framework React avec App Router
- **TypeScript**: Typage statique
- **TailwindCSS**: Styling
- **React Query**: Cache et état serveur
- **Zustand**: State management (à implémenter si besoin)

### Routage

- `/` - Page d'accueil
- `/login` - Connexion
- `/dashboard` - Tableau de bord (protégé)
- `/cauth-setup` - Configuration CAUTH (protégé)
- `/courses` - Liste des cours (protégé)
- `/scraping` - Jobs de scraping (protégé)
- `/library` - Bibliothèque (protégé)

## Base de Données (Supabase)

### Schéma

```
users              # Utilisateurs (extends auth.users)
cauth_tokens       # Tokens CAUTH chiffrés
courses            # Cours de l'utilisateur
videos             # Vidéos téléchargées
subtitles          # Sous-titres multilingues
quizzes            # Quiz et examens
scrape_jobs        # Jobs Celery en cours/complétés
```

### Relations

- `users` → `cauth_tokens` (1:1)
- `users` → `courses` (1:N)
- `courses` → `videos` (1:N)
- `videos` → `subtitles` (1:N)
- `courses` → `quizzes` (1:N)
- `users` → `scrape_jobs` (1:N)

### Storage

- Bucket `course-videos`: Vidéos et médias
- Bucket `course-resources`: Notebooks, fichiers

## Sécurité

### Chiffrement

Les tokens CAUTH sont chiffrés avec `cryptography.fernet` (AES-256) avant stockage.

### Row Level Security (RLS)

Toutes les tables ont des politiques RLS activées:
- Les utilisateurs ne voient que leurs propres données
- Validation côté Supabase en plus de l'API

### Authentification

- Supabase Auth pour les utilisateurs
- CAUTH Coursera stocké chiffré
- Validation automatique avant utilisation

## Déploiement

### Backend

- Docker Compose pour développement local
- Railway / Render pour production
- Variables d'environnement nécessaires:
  - Supabase credentials
  - Encryption key
  - Redis URL
  - SECRET_KEY

### Frontend

- Vercel pour production
- Variables d'environnement:
  - `NEXT_PUBLIC_SUPABASE_URL`
  - `NEXT_PUBLIC_SUPABASE_ANON_KEY`
  - `NEXT_PUBLIC_API_URL`

### Supabase

- Hébergé sur Supabase Cloud
- PostgreSQL mananaged
- Storage bucket configuré
- RLS activé

## Tests

### Backend

```bash
cd backend
pytest
```

Tests unitaires pour:
- Validation CAUTH
- Chiffrement/déchiffrement
- Scraping (mock)
- Parsing de quiz

### Frontend

```bash
cd frontend
npm test
```

Tests E2E avec Playwright pour:
- Flux d'authentification
- Configuration CAUTH
- Démarrer scraping
- Consulter library

## Monitoring

### Celery

- Flower pour dashboard (à configurer)
- Logs des tasks

### Supabase

- Dashboard Supabase pour métriques
- Logs de requêtes SQL

### Frontend

- Vercel Analytics
- Sentry pour erreurs

## Améliorations Futures

1. WebSockets pour updates temps réel
2. Compression vidéo automatique
3. Conversion HLS/DASH
4. Thumbnails automatiques
5. Recherche full-text
6. Partage de cours entre utilisateurs
7. Export PDF des quizzes
8. Modèle IA pour suggestions
