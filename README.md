# Portal_core

## encryption algorithm :

## hashing :

|-> password_hashing  
|-> verify_password  
|-> needs_rehash

-unification of the bcyrpt lib functionality that are currently in the main system ( rewrite not needed we are not actively maintaining)

+this code follows the open to extentsion closed for modification principle  
+critical changes would be considered direct changes to the bcrpyt module

## compression:

|-> compress_pdf
|-> compress_docx  
|-> decompress
|-> compare

-creation of fixed modes for accepted datatypes (pdf,docx) uses existing gzip module to achieve lossless compression of files uploaded ( rewrite not needed we are not actively maintaining)

+this code follows the open to extentsion closed for modification principle  
+critical changes would be considered direct changes to the bcrpyt module
