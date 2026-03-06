import os
import logging
from typing import List, Dict, Any
import google.generativeai as genai

logger = logging.getLogger(__name__)

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)


def rerank_products(user_query: str, candidates: List[Any], top_n: int = 5) -> List[Dict[str, Any]]:
    if not candidates:
        return []
    
    if not GEMINI_API_KEY or GEMINI_API_KEY == 'your_api_key_here':
        logger.warning("GEMINI_API_KEY not configured. Returning candidates as-is.")
        return _fallback_rerank(candidates, top_n)
    
    try:
        product_list = []
        for i, product in enumerate(candidates):
            product_list.append({
                'id': i,
                'name': product.name,
                'description': product.description,
                'price': str(product.price),
                'category': product.category
            })
        
        prompt = _create_rerank_prompt(user_query, product_list, top_n)
        
        model = genai.GenerativeModel('gemini-2.0-flash')
        response = model.generate_content(prompt)
        
        ranked_ids = _parse_gemini_response(response.text)
        
        results = []
        product_dict = {p['id']: candidates[p['id']] for p in product_list}
        
        for pid in ranked_ids:
            if pid in product_dict:
                product = product_dict[pid]
                results.append({
                    'product': product,
                    'reason': _get_reason_for_product(product, user_query)
                })
        
        ranked_set = set(ranked_ids)
        for i, product in enumerate(candidates):
            if i not in ranked_set:
                results.append({
                    'product': product,
                    'reason': 'Not ranked by AI'
                })
        
        return results[:top_n]
        
    except Exception as e:
        logger.error(f"Error calling Gemini API: {e}")
        return _fallback_rerank(candidates, top_n)


def _create_rerank_prompt(user_query: str, products: List[Dict], top_n: int) -> str:
    products_list = []
    for p in products:
        products_list.append(
            f"ID: {p['id']}, Name: {p['name']}, Description: {p['description']}, "
            f"Price: ${p['price']}, Category: {p['category']}"
        )
    products_text = "\n".join(products_list)
    
    prompt = f"""You are a product recommendation expert. Given the user's query: "{user_query}"

Here are the available products:
{products_text}

Based on the user's query, rank the top {top_n} most relevant products. 
Consider:
1. How well the product matches the user's needs/preferences
2. Product description relevance
3. Price-value consideration

Return ONLY a comma-separated list of product IDs in order of relevance (e.g., "0,3,5,1,2").
Do not include any other text.
"""
    return prompt


def _parse_gemini_response(response: str) -> List[int]:
    try:
        response = response.strip()
        parts = response.replace('\n', ',').split(',')
        ids = []
        for part in parts:
            part = part.strip()
            if part.isdigit():
                ids.append(int(part))
        return ids
    except Exception as e:
        logger.error(f"Error parsing Gemini response: {e}")
        return []


def _get_reason_for_product(product: Any, user_query: str) -> str:
    return f"Matches your search for: {user_query}"


def _fallback_rerank(candidates: List[Any], top_n: int) -> List[Dict[str, Any]]:
    results = []
    for product in candidates[:top_n]:
        results.append({
            'product': product,
            'reason': 'Available product (AI ranking unavailable)'
        })
    return results


def test_gemini_connection() -> bool:
    if not GEMINI_API_KEY or GEMINI_API_KEY == 'your_api_key_here':
        print("GEMINI_API_KEY is not set in .env file")
        return False
    
    try:
        model = genai.GenerativeModel('gemini-2.0-flash')
        response = model.generate_content("Hello, respond with 'API is working'")
        print(f"Gemini API response: {response.text}")
        return True
    except Exception as e:
        print(f"Error testing Gemini API: {e}")
        return False
