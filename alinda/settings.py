# In alinda/settings.py

from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
# MUST BE CORRECT: two underscores before and after 'file'
BASE_DIR = Path(__file__).resolve().parent.parent 


# Quick-start development settings - unsuitable for production
SECRET_KEY = 'your_actual_secret_key' # Use your existing key

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

# FIX: Required to run the server in development
ALLOWED_HOSTS = ['127.0.0.1', 'localhost']


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'lucky', # <--- Your app name
    # You can add the 'widget_tweaks', 'crispy_forms', etc. if you are using them
]

# ... (MIDDLEWARE remains unchanged) ...
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware', # <- ERROR 3: Required for sessions
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware', # <- ERROR 1: Required for user authentication
    'django.contrib.messages.middleware.MessageMiddleware', # <- ERROR 2: Required for messages/admin
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'alinda.urls' # <--- Your project name

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # DIRS is empty to avoid confusion and rely on your app folder
        'DIRS': [], 
        'APP_DIRS': True, # <--- This finds lucky/templates/lucky/*.html
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'alinda.wsgi.application' # <--- Your project name

# ... (DATABASES section must be present and correct) ...

# ... (Password validators remain unchanged) ...

# ... (Internationalization remains unchanged) ...

# Static files (CSS, JavaScript, Images)
STATIC_URL = 'static/'

# Static files must be configured to work properly
STATICFILES_DIRS = [BASE_DIR / "static"] 

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# --- AUTHENTICATION SETTINGS ---

# We do not have a CustomUser model defined, so we don't set this for now.
# AUTH_USER_MODEL = "mayondo_app.CustomUser" 

# alinda/settings.py

# ... (ensure DATABASES is configured)
LOGIN_URL = 'lucky:login'
LOGIN_REDIRECT_URL = 'lucky:task_list'
LOGOUT_REDIRECT_URL = 'lucky:login'
# ... (other settings above)

DATABASES = {
    'default': {
        # CRITICAL FIX: Specify the database engine
        'ENGINE': 'django.db.backends.sqlite3', 
        
        # Specify the location of the database file
        'NAME': BASE_DIR / 'db.sqlite3', 
    }
}

# ... (other settings below)