import math

words = {
    "cat":   [0.90, 0.10, 0.00],
    "dog":   [0.85, 0.10, 0.00],
    "pizza": [0.00, 0.95, 0.00],
    "burger":[0.05, 0.90, 0.00],
    "car":   [0.00, 0.00, 0.95],
}


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    len_a = math.sqrt(sum(x * x for x in a))
    len_b = math.sqrt(sum(y * y for y in b))
    return dot / (len_a * len_b)


print("cat vs dog   :", round(cosine(words["cat"], words["dog"]), 3))
print("cat vs pizza :", round(cosine(words["cat"], words["pizza"]), 3))
print("pizza vs burger:", round(cosine(words["pizza"], words["burger"]), 3))
print("cat vs car   :", round(cosine(words["cat"], words["car"]), 3))