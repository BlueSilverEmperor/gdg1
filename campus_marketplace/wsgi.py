"""
WSGI config for campus_marketplace project.

It exposes the WSGI callable as a module-level variable named `application`.
"""

import os
import shutil
from pathlib import Path

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_marketplace.settings')

application = get_wsgi_application()

if os.environ.get('VERCEL') and not os.environ.get('DATABASE_URL'):
    from django.conf import settings
    from django.core.management import call_command

    tmp_db = Path('/tmp/db.sqlite3')
    src_db = Path(settings.BASE_DIR) / 'db.sqlite3'
    if not tmp_db.exists():
        if src_db.exists():
            shutil.copy2(src_db, tmp_db)
        else:
            tmp_db.touch()
    settings.DATABASES['default']['NAME'] = str(tmp_db)
    try:
        call_command('migrate', interactive=False, verbosity=0)
    except Exception:
        pass

app = application