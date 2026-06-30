import gzip

def compress(file): #bytes -> bytes 
    if  not isinstance(file,bytes):
        raise ValueError("file is not in bytes format")

    compressed_file= gzip.compress(file,9)
    return compressed_file

def decompress(file): #bytes -> bytes 
    if  not isinstance(file,bytes):
        raise ValueError("file is not in bytes format")
    
    decompressed_file = gzip.decompress(file)
    return decompressed_file

def compare(compressed_file, original):   #bytes -> bytes 
    if not isinstance(compressed_file,bytes):
        raise ValueError("file is not in bytes format")
    if not isinstance(original,bytes):
        raise ValueError("file is not in byte format")
    
    originals= len(original)
    compressed_files= len(compressed_file)

    comparison_dict = {
    "original_size": originals,
    "compressed_size": compressed_files,
    "savings_bytes": originals-compressed_files,
    "savings_percent": ((originals-compressed_files)/originals)*100,
}
    return comparison_dict

