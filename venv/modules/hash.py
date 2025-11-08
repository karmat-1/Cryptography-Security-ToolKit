import hashlib


# text = "Hello, World!"
# hash_object = hashlib.sha256(text.encode())
# hash_digest = hash_object.hexdigest()
# print(f"SHA-256 hash of '{text}': {hash_digest}")

def hash_file(file_path):
    h = hashlib.new('sha256')
    with open(file_path, 'rb') as file:
        while True:
            chunk = file.read(8192)
            if chunk == b'':
                break
            h.update(chunk)
    return h.hexdigest()
def verify_integrity(file1, file2):
    hash1 = hash_file(file1)
    hash2 = hash_file(file2)
    print("Checking integrity betwween", file1, "and", file2)
    if hash1 == hash2:
        return "File is intact, no changes detected."
    else:
        return "File has been altered or corrupted."
    
if __name__ == "__main__":
    print("SHA-256 hash of file is:", hash_file(r"venv\sample_files\sample.txt"))
    print(verify_integrity(r"venv\sample_files\tech1.jpeg", r"venv\sample_files\tech2.jpeg")) # Should indicate files are identical
    print(verify_integrity(r"venv\sample_files\tech1.jpeg", r"venv\sample_files\tech3.jpeg")) # Should indicate files are different
    
    
