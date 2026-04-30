import hashlib

def generate_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()

original = input("Enter original file content: ")
current = input("Enter current file content: ")

hash1 = generate_hash(original)
hash2 = generate_hash(current)

print("\nOriginal Hash:", hash1)
print("Current Hash :", hash2)

if hash1 == hash2:
    print("✅ File Integrity Verified")
else:
    print("⚠️ File Modified")