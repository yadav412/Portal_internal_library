from portal_core.hashing import password_hashing, verify_password, needs_rehash

testscore= 0

hash = password_hashing("testpassword")

test1 =verify_password("testpassword", hash) 

test2= verify_password("wrongpassword", hash)  

test3= needs_rehash(hash)

if test1== True:
    testscore +=1
if test2 == False:
    testscore +=1
if test3 == False:
    testscore +=1 

testcoverage = (testscore/ 3)*100

print (testcoverage , "% test passed")