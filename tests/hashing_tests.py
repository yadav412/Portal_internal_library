from portal_core.hashing import password_hashing, verify_password, needs_rehash


hash = password_hashing("testpassword")

verify_password("testpassword", hash)     
verify_password("wrongpassword", hash)      
needs_rehash(hash)                        