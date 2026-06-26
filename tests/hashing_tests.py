from portal_core.hashing import hash_password, verify_password, needs_rehash


hash = hash_password("testpassword")

verify_password("testpassword", hash)     
verify_password("wrongpassword", hash)      
needs_rehash(hash)                        