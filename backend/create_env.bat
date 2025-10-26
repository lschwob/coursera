@echo off
echo Creating .env file...

(
echo SUPABASE_URL=your-supabase-url
echo SUPABASE_KEY=your-supabase-key
echo SUPABASE_SERVICE_KEY=your-service-key
echo ENCRYPTION_KEY=your-encryption-key
echo SECRET_KEY=your-jwt-secret
echo REDIS_URL=redis://localhost:6379/0
echo CORS_ORIGINS=http://localhost:3000
echo ENVIRONMENT=development
echo DEBUG=True
) > .env

echo.
echo .env file created!
echo Please edit it with your Supabase credentials.
echo See SETUP_ENV.md for instructions.
echo.
pause
