# Gemini AI Shop - Django Product Recommender

This Django project integrates Google Gemini AI for intelligent product recommendations.

## Features
- Product management via Django Admin
- AI-powered recommendations using Gemini API
- Fallback logic when AI service is unavailable
- Responsive UI with Bootstrap

## Setup Instructions

### 1. Install Dependencies
```bash
pip install django python-dotenv google-generativeai
```

### 2. Configure Environment Variables
Edit the `.env` file and add your Gemini API key:
```
GEMINI_API_KEY=your_actual_api_key_here
```
Get your API key from: https://aistudio.google.com/app/apikey

### 3. Run Migrations
```bash
python manage.py migrate
```

### 4. Create Admin User
```
bash
python manage.py createsuperuser
```

### 5. Add Products
1. Run the server: `python manage.py runserver`
2. Go to http://localhost:8000/admin/
3. Login and add some products

### 6. Test Gemini API
```
bash
python manage.py shell < shop/services/gemini_test.py
```

### 7. Run the Server
```
bash
python manage.py runserver
```
Visit http://localhost:8000/ to see the recommendation page.

## Project Structure
```
.
├── .env                    # Environment variables (API keys)
├── .gitignore             # Git ignore rules
├── manage.py              # Django management script
├── gemini_shop/           # Django project settings
│   ├── settings.py        # Project settings
│   └── urls.py            # URL routing
└── shop/                  # Main application
    ├── models.py          # Product model
    ├── admin.py           # Admin configuration
    ├── views.py           # Views
    ├── forms.py           # Forms
    ├── urls.py            # App URLs
    ├── services/          # Business logic
    │   ├── candidates.py  # Database candidate generation
    │   ├── gemini_rerank.py   # AI reranking
    │   ├── recommender.py # Combined recommender
    │   └── gemini_test.py # API test
    └── templates/shop/    # HTML templates
        └── recommend.html # Recommendation UI
```

## How It Works
1. **Candidate Generation**: Products are fetched from the database
2. **AI Reranking**: Gemini AI analyzes products against user query
3. **Recommendations**: Top products are returned with explanations
4. **Fallback**: If AI fails, returns database results as-is

## Error Handling
- Missing API key → Uses fallback ranking
- API rate limit → Uses fallback ranking
- Network error → Uses fallback ranking
