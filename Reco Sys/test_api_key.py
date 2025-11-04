"""
Quick test script to verify TMDB API key configuration
Run this after adding your API key to backend/.env
"""

import requests
import json
from typing import Dict, Any

BASE_URL = "http://127.0.0.1:8000/api/tmdb"

def print_header(text: str):
    """Print a formatted header"""
    print("\n" + "="*80)
    print(f"  {text}")
    print("="*80 + "\n")

def print_success(text: str):
    """Print success message"""
    print(f"✅ {text}")

def print_error(text: str):
    """Print error message"""
    print(f"❌ {text}")

def print_info(text: str):
    """Print info message"""
    print(f"ℹ️  {text}")

def test_backend_running() -> bool:
    """Test if backend is running"""
    print_info("Testing if backend is running...")
    try:
        response = requests.get("http://127.0.0.1:8000/health", timeout=5)
        if response.status_code == 200:
            print_success("Backend is running on http://127.0.0.1:8000")
            return True
        else:
            print_error(f"Backend returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print_error("Backend is not running!")
        print_info("Start it with: cd backend && python -m uvicorn main:app --reload")
        return False
    except Exception as e:
        print_error(f"Error: {str(e)}")
        return False

def test_api_key_health() -> Dict[str, Any]:
    """Test TMDB API key configuration"""
    print_info("Checking TMDB API key configuration...")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=10)
        data = response.json()
        
        print(f"\nHealth Check Response:")
        print(json.dumps(data, indent=2))
        
        if data.get("status") == "ok":
            print_success("TMDB API key is configured correctly!")
            print_success(f"API key length: {data.get('api_key_length')} characters")
            print_success("TMDB API is responding")
            return {"success": True, "data": data}
        else:
            print_error("TMDB API key is NOT configured correctly")
            print_error(f"Message: {data.get('message')}")
            if data.get("instructions"):
                print_info(f"Instructions: {data.get('instructions')}")
            return {"success": False, "data": data}
            
    except Exception as e:
        print_error(f"Error checking API key: {str(e)}")
        return {"success": False, "error": str(e)}

def test_trending_endpoint() -> bool:
    """Test trending movies endpoint"""
    print_info("Testing trending movies endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/trending", timeout=15)
        
        if response.status_code == 200:
            data = response.json()
            results = data.get("results", [])
            print_success(f"Trending endpoint working!")
            print_success(f"Fetched {len(results)} trending movies")
            
            if results:
                first_movie = results[0]
                print(f"\n  First movie: {first_movie.get('title')}")
                print(f"  Rating: ⭐ {first_movie.get('rating')}")
                print(f"  Release: {first_movie.get('release_date', 'N/A')}")
            
            return True
        else:
            print_error(f"Trending endpoint failed with status {response.status_code}")
            try:
                error_data = response.json()
                print_error(f"Error: {json.dumps(error_data, indent=2)}")
            except:
                print_error(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print_error(f"Error testing trending endpoint: {str(e)}")
        return False

def test_search_endpoint() -> bool:
    """Test search endpoint"""
    print_info("Testing search endpoint with query 'batman'...")
    try:
        response = requests.get(f"{BASE_URL}/search", params={"q": "batman"}, timeout=15)
        
        if response.status_code == 200:
            data = response.json()
            results = data.get("results", [])
            total = data.get("total_results", 0)
            
            print_success(f"Search endpoint working!")
            print_success(f"Found {total} total results for 'batman'")
            print_success(f"Showing {len(results)} movies")
            
            if results:
                print(f"\n  Top 3 Batman movies:")
                for i, movie in enumerate(results[:3], 1):
                    print(f"  {i}. {movie.get('title')} ({movie.get('release_date', 'N/A')[:4]}) - ⭐ {movie.get('rating')}")
            
            return True
        else:
            print_error(f"Search endpoint failed with status {response.status_code}")
            try:
                error_data = response.json()
                print_error(f"Error: {json.dumps(error_data, indent=2)}")
            except:
                print_error(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print_error(f"Error testing search endpoint: {str(e)}")
        return False

def main():
    """Run all tests"""
    print_header("🧪 TMDB API Key Configuration Test")
    
    # Test 1: Backend running
    if not test_backend_running():
        print("\n" + "="*80)
        print_error("Backend is not running. Please start it first.")
        print_info("Command: cd backend && python -m uvicorn main:app --reload")
        print("="*80)
        return
    
    print()
    
    # Test 2: API key health check
    health_result = test_api_key_health()
    
    print()
    
    if not health_result.get("success"):
        print_header("❌ API Key Not Configured")
        print_error("Your TMDB API key is not configured correctly.")
        print()
        print_info("Follow these steps:")
        print("  1. Get your API key from: https://www.themoviedb.org/settings/api")
        print("  2. Open backend/.env file")
        print("  3. Replace 'your_tmdb_api_key_here' with your actual API key")
        print("  4. Save the file")
        print("  5. Restart the backend server")
        print("  6. Run this test again")
        print()
        print_info("See FIX_API_KEY.md for detailed instructions")
        print("="*80)
        return
    
    # Test 3: Trending endpoint
    trending_success = test_trending_endpoint()
    
    print()
    
    # Test 4: Search endpoint
    search_success = test_search_endpoint()
    
    # Summary
    print_header("📊 Test Summary")
    
    tests = [
        ("Backend Running", True),
        ("API Key Configured", health_result.get("success")),
        ("Trending Endpoint", trending_success),
        ("Search Endpoint", search_success)
    ]
    
    for test_name, result in tests:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    print("\n" + "="*80)
    
    all_passed = all(result for _, result in tests)
    
    if all_passed:
        print_success("All tests passed! Your TMDB integration is working perfectly! 🎉")
        print()
        print_info("You can now:")
        print("  • Open http://localhost:3000/movies in your browser")
        print("  • See trending movies load automatically")
        print("  • Search for movies using the search bar")
        print("  • Click on movies to see details")
    else:
        print_error("Some tests failed. Please check the errors above.")
        print()
        print_info("Common issues:")
        print("  • API key not configured: See FIX_API_KEY.md")
        print("  • Backend not restarted: Restart with Ctrl+C and run again")
        print("  • Invalid API key: Check your key at https://www.themoviedb.org/settings/api")
    
    print("="*80 + "\n")

if __name__ == "__main__":
    main()

