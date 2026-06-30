from portal_core.compression import compress_pdf , compare ,decompress, compress_docx
import time
import os

start_time =time.perf_counter()
script_dir = os.path.dirname(os.path.abspath(__file__))
pdf_path = os.path.join(script_dir, "Clark_resume_2026.pdf")
with open(pdf_path, "rb") as file:
    content =file.read()

content2=content 

content =compress_pdf(content)
decompress(content)
end_time = time.perf_counter()
execution_time = end_time - start_time

print(f"Execution time pdf: {execution_time:.6f} seconds")

print(compare(content,content2))

start_time_docx= time.perf_counter()

script_dir = os.path.dirname(os.path.abspath(__file__))
pdf_path = os.path.join(script_dir, "Yadav_Singh_Resume.docx")
with open(pdf_path, "rb") as file:
    content3 =file.read()

content4=content3

content3 =compress_docx(content3)
decompress(content3)

end_time= time.perf_counter()
execution_time = end_time - start_time

print(f"Execution time docx: {execution_time:.6f} seconds")

print(compare(content3,content4))
