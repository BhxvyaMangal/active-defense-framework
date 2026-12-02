import json, os, random
from faker import Faker
from werkzeug.security import generate_password_hash
from crypto import encrypt_for_user

os.makedirs("secure", exist_ok=True)
fake = Faker("en_IN")
users = {"alice": "Alice@123", "bob": "Bob@123"}

json.dump({u: generate_password_hash(p) for u, p in users.items()},
          open("secure/users.json", "w"))

for u in users:
    records = [{"id": i, "name": fake.name(), "email": fake.email(),
                "account_no": fake.bban(), "balance": round(random.uniform(1000, 500000), 2)}
               for i in range(1, 31)]
    encrypt_for_user(u, json.dumps(records).encode())

print("Users and encrypted data created successfully.")