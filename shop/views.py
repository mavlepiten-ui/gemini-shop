from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt

from .forms import RecommendationForm
from .services.recommender import get_recommendations


def recommend_view(request):
    recommendations = []
    query = None
    
    if request.method == 'POST':
        form = RecommendationForm(request.POST)
        if form.is_valid():
            query = form.cleaned_data['query']
            top_n = form.cleaned_data.get('top_n', 5)
            recommendations = get_recommendations(query, top_n)
    else:
        form = RecommendationForm()
    
    context = {
        'form': form,
        'recommendations': recommendations,
        'query': query
    }
    return render(request, 'shop/recommend.html', context)


@require_http_methods(["POST"])
@csrf_exempt
def recommend_api(request):
    query = request.POST.get('query', '')
    top_n = int(request.POST.get('top_n', 5))
    
    if not query:
        return JsonResponse({
            'success': False,
            'error': 'Query is required'
        })
    
    try:
        recommendations = get_recommendations(query, top_n)
        results = []
        for rec in recommendations:
            results.append({
                'id': rec['product'].id,
                'name': rec['product'].name,
                'description': rec['product'].description,
                'price': str(rec['product'].price),
                'category': rec['product'].category,
                'reason': rec['reason']
            })
        
        return JsonResponse({
            'success': True,
            'recommendations': results
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        })
