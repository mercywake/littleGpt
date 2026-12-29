import torch

# 1.my training text
text = "hello gpt! hello little gpt"

# 2.chars set

chars = sorted(set(text))

# 3.make kv cache:
# stoi means string to int
stoi = {ch: i for i, ch in enumerate(chars)}
# and itos means int to string
itos = {i: ch for ch, i in stoi.items()}

# 4.make chars into number , we use torch
data = torch.tensor(
    [stoi[ch] for ch in text],
    dtype=torch.long
)

# 5.set max size in each loop
block_size = 3

x = data[:block_size]
y = data[1:block_size+1]

print(x,y) #tensor([4, 2, 6]) tensor([2, 6, 6])
