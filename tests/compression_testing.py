from portal_core.compression import compress_pdf , compare ,decompress, compress_docx

import os
script_dir = os.path.dirname(os.path.abspath(__file__))
pdf_path = os.path.join(script_dir, "Clark_resume_2026.pdf")
with open(pdf_path, "rb") as file:
    content =file.read()

content2=content 

content =compress_pdf(content)
decompress(content)
print(compare(content,content2))

script_dir = os.path.dirname(os.path.abspath(__file__))
pdf_path = os.path.join(script_dir, "Yadav_Singh_Resume.docx")
with open(pdf_path, "rb") as file:
    content3 =file.read()

content4=content3

content3 =compress_docx(content3)
decompress(content3)
print(compare(content3,content4))
