# Security baseline – 2026-12-16

- Anonymous GET /recipes → 200 OK, returns all recipes including is_public: false (e.g. "Secret family hot sauce").
- Anonymous PATCH /recipes/2 → 200 OK, updates recipe 2 ("Overnight oats (HACKED)").
- Anonymous DELETE /recipes/2 → 204 NO CONTENT, recipe 2 is removed from GET /recipes results.