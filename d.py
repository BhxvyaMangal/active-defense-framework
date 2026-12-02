import hashlib, random, json, time
from faker import Faker

def decoy_records(cid, n=30):
    seed = int(hashlib.sha256(cid.encode()).hexdigest(), 16) % 10**8
    fake, rng = Faker("en_IN"), random.Random(seed)
    fake.seed_instance(seed)
    return [{"id": i, "name": fake.name(), "email": fake.email(),
             "account_no": fake.bban(), "balance": round(rng.uniform(1000, 500000), 2)}
            for i in range(1, n + 1)]

def tarpit_stream(cid):
    recs = decoy_records(cid)
    yield "[\n"
    for i, r in enumerate(recs):
        yield json.dumps(r) + (",\n" if i < len(recs) - 1 else "\n")
        time.sleep(random.uniform(0.2, 1.5))
    yield "]"