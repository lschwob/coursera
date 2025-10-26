# Mode sans Redis (Développement)

Si vous ne voulez pas installer Redis, vous pouvez utiliser un mode "sans queue" pour le développement.

## Modifier le backend pour fonctionner sans Celery

### Option 1: Utiliser un mode synchronne simple

Modifiez `backend/routers/scraping.py` pour faire le scraping de manière synchrone:

```python
from fastapi import APIRouter, HTTPException, BackgroundTasks
import asyncio
from services.coursera_scraper import get_course_details, download_video
from services.coursera_auth import get_user_cauth
from services.supabase_client import get_supabase_admin_client


router = APIRouter()


class ScrapeCourseRequest(BaseModel):
    course_id: str
    course_name: str
    user_id: str


@router.post("/course")
async def start_scrape(request: ScrapeCourseRequest, background_tasks: BackgroundTasks):
    """Start scraping a Coursera course (synchronous version)"""
    try:
        # Run scraping in background
        background_tasks.add_task(
            scrape_course_sync,
            request.course_id,
            request.course_name,
            request.user_id
        )
        return {"job_id": "manual", "status": "started"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


async def scrape_course_sync(course_id: str, course_name: str, user_id: str):
    """Synchronous scraping function"""
    try:
        # Get user's CAUTH token
        cauth_token = await get_user_cauth(user_id)
        if not cauth_token:
            raise Exception("No CAUTH token found for user")
        
        # Get course details
        course_details = await get_course_details(course_id, cauth_token)
        
        # Store in database
        supabase = get_supabase_admin_client()
        
        # Save course
        result = supabase.table("courses").insert({
            "user_id": user_id,
            "course_id": course_id,
            "course_name": course_name,
            "metadata": course_details
        }).execute()
        
        # Update job status
        supabase.table("scrape_jobs").upsert({
            "id": "manual",
            "user_id": user_id,
            "course_id": course_id,
            "status": "completed",
            "progress": 100,
            "step": "completed"
        }).execute()
        
    except Exception as e:
        print(f"Error scraping: {e}")
```

### Option 2: Utiliser SQLite comme broker (non recommandé pour production)

Installez `kombu` avec support SQLite:

```bash
pip install kombu[sqlalchemy] sqlalchemy
```

Puis modifiez `backend/tasks/celery_app.py`:

```python
from celery import Celery

celery_app = Celery(
    "coursera_platform",
    broker="sqla+sqlite:///celery_broker.db",
    backend="db+sqlite:///celery_results.db"
)
```

## Meilleure solution: Installer Redis

Redis est le broker recommandé pour Celery. Sur Windows avec Docker:

```powershell
docker run -d -p 6379:6379 --name coursera-redis redis:7-alpine
```

Vérifier que Redis fonctionne:

```powershell
docker ps | findstr redis
```

## Avantages de chaque approche

### Avec Redis (Recommandé pour production)
- ✅ Performant
- ✅ Persistant
- ✅ Monitoring avancé
- ❌ Nécessite Redis (Docker ou installation native)

### Sans Redis (Développement simple)
- ✅ Pas de dépendance externe
- ✅ Facile à démarrer
- ❌ Pas de persistence
- ❌ Monitoring limité
- ❌ Performance réduite
