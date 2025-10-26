# Configuration du fichier .env

## Étapes

1. Le fichier `.env` a été créé avec des valeurs par défaut
2. Modifiez-le avec vos vraies clés:

```env
SUPABASE_URL=https://votre-projet.supabase.co
SUPABASE_KEY=votre-anon-key
SUPABASE_SERVICE_KEY=votre-service-key
ENCRYPTION_KEY=votre-clé-générée
SECRET_KEY=votre-secret-key
```

## Générer ENCRYPTION_KEY

```powershell
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

## Générer SECRET_KEY

Généré une chaîne aléatoire:
- Option 1: `python -c "import secrets; print(secrets.token_urlsafe(32))"`
- Option 2: `openssl rand -hex 32`
- Option 3: Utiliser un générateur en ligne

## Obtenir les clés Supabase

1. Allez sur https://supabase.com
2. Connectez-vous
3. Sélectionnez votre projet
4. Allez dans Settings > API
5. Copiez:
   - **Project URL** → `SUPABASE_URL`
   - **anon public** key → `SUPABASE_KEY`
   - **service_role** key → `SUPABASE_SERVICE_KEY`

## Important

Ne commit JAMAIS le fichier `.env` avec vos vraies clés!
