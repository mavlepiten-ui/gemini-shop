import logging
from typing import List, Dict, Any

from .candidates import get_candidates, get_all_products
from .gemini_rerank import rerank_products

logger = logging.getLogger(__name__)


def get_recommendations(user_query: str, top_n: int = 5, use_ai: bool = True) -> List[Dict[str, Any]]:
    candidates = get_candidates(query=user_query, limit=20)
    
    if not candidates:
        logger.info("No candidates found from query, fetching all products")
        candidates = get_all_products(limit=20)
    
    if not candidates:
        logger.warning("No products found in database")
        return []
    
    if use_ai:
        try:
            recommendations = rerank_products(user_query, candidates, top_n)
            logger.info(f"Got {len(recommendations)} AI-powered recommendations")
            return recommendations
        except Exception as e:
            logger.error(f"Error in AI reranking: {e}")
    
    return _basic_recommendations(candidates, top_n)


def _basic_recommendations(candidates: List[Any], top_n: int) -> List[Dict[str, Any]]:
    results = []
    for product in candidates[:top_n]:
        results.append({
            'product': product,
            'reason': 'Matches your search criteria'
        })
    return results


def get_recommendations_by_category(category: str, top_n: int = 5) -> List[Dict[str, Any]]:
    candidates = get_candidates(category=category, limit=20)
    
    if not candidates:
        return []
    
    results = []
    for product in candidates[:top_n]:
        results.append({
            'product': product,
            'reason': f'Popular in {category}'
        })
    return results
