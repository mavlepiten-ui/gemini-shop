# Deploying to Render

## Prerequisites
1. A [Render](https://render.com) account
2. A [GitHub](https://github.com) repository with your code pushed
3. A [Google Gemini API key](https://aistudio.google.com/app/apikey)

## Step-by-Step Deployment Guide

### Step 1: Push Your Code to GitHub
Make sure all the following files are committed to your GitHub repository:
- `manage.py`
- `requirements.txt` (created)
- `build.sh` (created)
- `gemini_shop/settings.py` (updated)
- `gemini_shop/`
- `shop/`
- `.gitignore`

### Step 2: Create a PostgreSQL Database on Render
1. Go to [Render Dashboard](https://dashboard.render.com)
2. Click **New** → **PostgreSQL**
3. Fill in the details:
   - **Name**: `gemini-shop-db` (or your preferred name)
   - **Database Name**: `gemini_shop`
   - **User**: `postgres`
4. Click **Create Database**
5. Wait for the database to be provisioned, then copy the **Internal Database URL**

### Step 3: Create a Web Service on Render
1. Go to [Render Dashboard](https://dashboard.render.com)
2. Click **New** → **Web Service**
3. Connect your GitHub repository
4. Configure the web service:
   - **Name**: `gemini-shop` (or your preferred name)
   - **Runtime**: `Python`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn gemini_shop.wsgi:application`
   - **Plan**: Free (for testing) or paid

### Step 4: Set Environment Variables
In the Render web service dashboard, go to the **Environment** tab and add these variables:

| Key | Value |
|-----|-------|
| `DATABASE_URL` | The PostgreSQL internal URL you copied in Step 2 |
| `SECRET_KEY` | A secure random string (generate at https://djecrety.ir/) |
| `DEBUG` | `False` |
| `GEMINI_API_KEY` | Your Google Gemini API key |

### Step 5: Deploy
1. Click **Create Web Service**
2. Render will automatically run the build command and deploy your app
3. Wait for the deployment to complete (may take a few minutes)

### Step 6: Create Admin User
After deployment, you need to create a superuser to manage products:

1. Go to your Render service dashboard
2. Click on **Shell** to open a shell
3. Run: `python manage.py createsuperuser`
4. Follow the prompts to create your admin account

### Step 7: Access Your App
- Your app will be available at: `https://your-service-name.onrender.com`
- Admin panel: `https://your-service-name.onrender.com/admin/`

## Files Created for Deployment

### requirements.txt
```
Django>=4.2,<6.0
python-dotenv
google-generativeai
gunicorn
dj-database-url
psycopg2-binary
whitenoise
```

### build.sh
```bash
#!/bin/bash
set -e
pip install -r requirements.txt
python manage.py migrate --noinput
python manage.py collectstatic --noinput
```

## Troubleshooting

### Database Connection Issues
- Make sure `DATABASE_URL` is correctly set in Render environment variables
- The PostgreSQL database and web service must be in the same region

### Static Files Not Loading
- Ensure `whitenoise` is in requirements.txt
- Make sure `build.sh` runs `collectstatic`

### Gemini API Errors
- Verify your `GEMINI_API_KEY` is set correctly
- Check your API quota at https://aistudio.google.com/app/apikey

### 500 Error on First Visit
- Run migrations in the Render shell: `python manage.py migrate`
- Check the logs in Render dashboard for specific errors

