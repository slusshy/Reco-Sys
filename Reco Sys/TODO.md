# TODO: Improve backend/routers/recommendations.py

## Steps to Complete
- [x] Extract constants (TMDB_BASE_URL, TMDB_IMAGE_BASE_URL, filler words, etc.) to top of file
- [x] Add logging setup using Python's logging module
- [x] Create helper function: normalize_query(query: str) -> str
- [x] Create helper function: detect_content_type(normalized_query: str) -> str
- [x] Improve remove_filler_words: exclude genre terms like "sci-fi", "thriller", etc.
- [x] Create helper function: search_tmdb(search_term: str) -> List[Dict]
- [x] Create helper function: search_static(content_type: str, query: str) -> List[Dict]
- [x] Refactor search_recommendations to use these helpers
- [x] Add better error handling and retries for TMDB API
- [ ] Test with various queries: "sci-fi movies", "thriller books", etc.
- [ ] Ensure no empty results and natural responses
