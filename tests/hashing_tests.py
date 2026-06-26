


hash = hash_password("testpassword")
verify_password("testpassword", hash)       → True
verify_password("wrongpassword", hash)      → False
needs_rehash(hash)                          → False (just made it, rounds match)