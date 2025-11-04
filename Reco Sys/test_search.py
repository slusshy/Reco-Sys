"""
Test script for TMDB search functionality
Run this to verify the search endpoint is working correctly
"""

import requests
import json
from typing import Dict, Any

BASE_URL = "http://127.0.0.1:8000/api"

def print_separator():
    print("\n" + "="*80 + "\n")

def test_health_check() -> bool:
    """Test if backend is running"""
    print("🔍 Testing Backend Health...")
    try:
        response = requests.get("http://127.0.0.1:8000/health")
        if response.status_code == 200:
            print("✅ Backend is running!")
            return True
        else:
            print(f"❌ Backend returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Backend is not running!")
        print("   Start it with: cd backend && python -m uvicorn main:app --reload")
        return False

def test_trending_movies() -> bool:
    """Test trending movies endpoint"""
    print("🔍 Testing Trending Movies Endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/tmdb/trending")
        
        if response.status_code == 200:
            data = response.json()
            results = data.get("results", [])
            print(f"✅ Trending endpoint working!")
            print(f"   Found {len(results)} trending movies")
            
            if results:
                first_movie = results[0]
                print(f"   First movie: {first_movie.get('title')}")
                print(f"   Rating: {first_movie.get('rating')}")
            
            return True
        elif response.status_code == 500:
            error_detail = response.json().get("detail", "Unknown error")
            if "API key not configured" in error_detail:
                print("❌ TMDB API key not configured!")
                print("   Please add your TMDB API key to backend/.env")
                print("   TMDB_API_KEY=your_actual_key_here")
            else:
                print(f"❌ Server error: {error_detail}")
            return False
        else:
            print(f"❌ Unexpected status code: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def test_search_movies(query: str) -> bool:
    """Test movie search endpoint"""
    print(f"🔍 Testing Search for '{query}'...")
    try:
        response = requests.get(f"{BASE_URL}/tmdb/search", params={"q": query})
        
        if response.status_code == 200:
            data = response.json()
            results = data.get("results", [])
            total = data.get("total_results", 0)
            cached = data.get("cached", False)
            
            print(f"✅ Search endpoint working!")
            print(f"   Query: {query}")
            print(f"   Total results: {total}")
            print(f"   Showing: {len(results)} movies")
            print(f"   Cached: {'Yes' if cached else 'No'}")
            
            if results:
                print(f"\n   Top 3 results:")
                for i, movie in enumerate(results[:3], 1):
                    print(f"   {i}. {movie.get('title')} ({movie.get('release_date', 'N/A')[:4]}) - ⭐ {movie.get('rating')}")
            else:
                print("   No movies found for this query")
            
            return True
        elif response.status_code == 500:
            error_detail = response.json().get("detail", "Unknown error")
            if "API key not configured" in error_detail:
                print("❌ TMDB API key not configured!")
                print("   Please add your TMDB API key to backend/.env")
            else:
                print(f"❌ Server error: {error_detail}")
            return False
        else:
            print(f"❌ Unexpected status code: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def test_cache_stats() -> bool:
    """Test cache statistics endpoint"""
    print("🔍 Testing Cache Statistics...")
    try:
        response = requests.get(f"{BASE_URL}/tmdb/cache/stats")
        
        if response.status_code == 200:
            data = response.json()
            stats = data.get("cache_stats", {})
            
            print(f"✅ Cache stats endpoint working!")
            print(f"   Total entries: {stats.get('total_entries', 0)}")
            print(f"   Active entries: {stats.get('active_entries', 0)}")
            print(f"   Expired entries: {stats.get('expired_entries', 0)}")
            print(f"   TTL: {data.get('ttl_minutes', 0)} minutes")
            
            return True
        else:
            print(f"❌ Unexpected status code: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def test_empty_search() -> bool:
    """Test search with empty query (should fail validation)"""
    print("🔍 Testing Empty Search Query...")
    try:
        response = requests.get(f"{BASE_URL}/tmdb/search", params={"q": ""})
        
        if response.status_code == 422:
            print("✅ Empty query validation working!")
            print("   Correctly rejected empty search")
            return True
        else:
            print(f"⚠️  Expected 422, got {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("\n" + "="*80)
    print("🧪 TMDB Search Functionality Test Suite")
    print("="*80)
    
    results = []
    
    # Test 1: Health Check
    print_separator()
    results.append(("Health Check", test_health_check()))
    
    # Only continue if backend is running
    if not results[0][1]:
        print_separator()
        print("❌ Backend is not running. Please start it first.")
        print("   Command: cd backend && python -m uvicorn main:app --reload")
        return
    
    # Test 2: Trending Movies
    print_separator()
    results.append(("Trending Movies", test_trending_movies()))
    
    # Test 3: Search - Batman
    print_separator()
    results.append(("Search: Batman", test_search_movies("batman")))
    
    # Test 4: Search - Inception
    print_separator()
    results.append(("Search: Inception", test_search_movies("inception")))
    
    # Test 5: Search - Avengers
    print_separator()
    results.append(("Search: Avengers", test_search_movies("avengers")))
    
    # Test 6: Search - Non-existent movie
    print_separator()
    results.append(("Search: Non-existent", test_search_movies("xyzabc123notamovie")))
    
    # Test 7: Cache Stats
    print_separator()
    results.append(("Cache Statistics", test_cache_stats()))
    
    # Test 8: Empty Search
    print_separator()
    results.append(("Empty Query Validation", test_empty_search()))
    
    # Test 9: Search Batman again (should be cached)
    print_separator()
    print("🔍 Testing Cache (searching 'batman' again)...")
    results.append(("Cached Search: Batman", test_search_movies("batman")))
    
    # Summary
    print_separator()
    print("📊 TEST SUMMARY")
    print("="*80)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    print(f"\n{'='*80}")
    print(f"Results: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
    print(f"{'='*80}\n")
    
    if passed == total:
        print("🎉 All tests passed! Search functionality is working perfectly!")
    elif passed > 0:
        print("⚠️  Some tests failed. Check the output above for details.")
    else:
        print("❌ All tests failed. Please check your setup:")
        print("   1. Is the backend running?")
        print("   2. Is the TMDB API key configured in backend/.env?")
        print("   3. Is the API key valid?")

if __name__ == "__main__":
    main()

