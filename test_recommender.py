import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gemini_shop.settings')
django.setup()

from shop.services.recommender import get_recommendations

print("Testing Recommendation System")
print("=" * 50)

# Test 1: Search for wireless headphones
print("\nTest 1: Search for 'wireless headphones'")
print("-" * 50)
results = get_recommendations('wireless headphones', top_n=5)
for r in results:
    print(f"- {r['product'].name} - ${r['product'].price}")
    print(f"  Reason: {r['reason']}")

# Test 2: Search for keyboard
print("\n\nTest 2: Search for 'keyboard'")
print("-" * 50)
results = get_recommendations('keyboard', top_n=5)
for r in results:
    print(f"- {r['product'].name} - ${r['product'].price}")
    print(f"  Reason: {r['reason']}")

# Test 3: Search for accessories
print("\n\nTest 3: Search for 'accessories'")
print("-" * 50)
results = get_recommendations('accessories', top_n=5)
for r in results:
    print(f"- {r['product'].name} - ${r['product'].price}")
    print(f"  Reason: {r['reason']}")

print("\n" + "=" * 50)
print("Testing complete!")
