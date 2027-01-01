from sentence_transformers import SentenceTransformer, util

model=SentenceTransformer("all-MiniLM-L6-V2")

sentences = [
    "How do I get a refund?",
    "I want my money back",
    "What is the capital of France?",
]

emb = model.encode(sentences)
print("Shape:", emb.shape)
print("First 5 numbers:", emb[0][:5])

print("refund vs money back :", round(float(util.cos_sim(emb[0], emb[1])), 3))
print("refund vs France:",round(float(util.cos_sim(emb[0], emb[2])), 3))