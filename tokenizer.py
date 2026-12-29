# from torch.distributed.algorithms import join

text = "hello gpt"
# chars dic
chars = sorted(set(text))
print("chars:",chars)

# chars -> int
stoi = {ch: i for i, ch in enumerate(chars)}

print("int:", stoi)

# the next two lines used for test
stoi[""] = '<UNK>'

print(stoi.get('1'))
# int -> chars
itos = {i: ch for ch, i in stoi.items()}
print('chars:', itos)

# encode
encode = lambda s: [stoi[ch] for ch in s]

tokens = encode(text)
print("encoded:",tokens)

# decode
decode = lambda ids: "".join(itos[i] for i in ids)

print("decoded:",decode(tokens))

#token
tokens = encode(text)

print("tokens:", tokens)
