# Guide de Contribution

## Structure du Projet

```
CourseraPlatform/
├── backend/          # API FastAPI
│   ├── routers/     # Endpoints API
│   ├── services/    # Logique métier
│   ├── tasks/       # Celery tasks
│   └── tests/       # Tests
├── frontend/        # Next.js app
│   ├── app/         # Pages
│   ├── components/  # Composants React
│   └── lib/         # Utilitaires
└── supabase/        # Migrations DB
```

## Standards de Code

### Backend (Python)

- Utiliser Black pour le formatage
- Type hints obligatoires
- Docstrings pour les fonctions
- Tests unitaires pour chaque service

```bash
cd backend
black .
isort .
pytest
```

### Frontend (TypeScript)

- ESLint + Prettier
- TypeScript strict mode
- Composants fonctionnels
- Hooks custom pour la logique

```bash
cd frontend
npm run lint
npm test
```

## Workflow

1. Créer une branche: `git checkout -b feature/nom-feature`
2. Commit: `git commit -m "feat: ajouter fonctionnalité X"`
3. Push: `git push origin feature/nom-feature`
4. Créer une Pull Request

## Conventions de Commit

- `feat:` Nouvelle fonctionnalité
- `fix:` Correction de bug
- `docs:` Documentation
- `style:` Formatage
- `refactor:` Refactoring
- `test:` Tests
- `chore:` Maintenance

## Tests

### Backend

```bash
cd backend
pytest tests/
```

### Frontend

```bash
cd frontend
npm test
```

## Questions?

Ouvrir une issue sur GitHub.
