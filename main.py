
from collections import defaultdict

sentences = [
    "I am going to college",
    "I am going to school",
    "I love Python",
    "I love machine learning",
    "Python is easy",
    "Machine learning is interesting"
]

model = defaultdict(list)

for sentence in sentences:
    words = sentence.lower().split()
    for i in range(len(words) - 1):
        model[words[i]].append(words[i + 1])

text = input("Enter a sentence: ").lower().split()

if text and text[-1] in model:
    print("Next word:", model[text[-1]][0])
else:
    print("No prediction found")



