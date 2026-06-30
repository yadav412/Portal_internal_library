from portal_core.compression import compress , compare ,decompress

import os
script_dir = os.path.dirname(os.path.abspath(__file__))
pdf_path = os.path.join(script_dir, "Clark_resume_2026.pdf")
with open(pdf_path, "rb") as file:
    content =file.read()

content2=content 

content =compress(content)
decompress(content)
print(compare(content,content2))