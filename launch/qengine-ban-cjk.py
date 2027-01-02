import json, sys
from tokenizers import Tokenizer
RANGES = [(0x3040, 0x30FF), (0x3400, 0x4DBF), (0x4E00, 0x9FFF), (0xAC00, 0xD7A3), (0xF900, 0xFAFF)]
starts = {chr(c).encode()[:n] for a, b in RANGES for c in range(a, b + 1) for n in (1, 2)}
keep = [*range(33, 127), *range(161, 173), *range(174, 256)]
byte = {chr(b): b for b in keep}
byte.update({chr(256 + i): b for i, b in enumerate(b for b in range(256) if b not in keep)})
tok = Tokenizer.from_file(sys.argv[1] + "/tokenizer.json")
special, bans = tok.get_added_tokens_decoder(), {}
for text, i in tok.get_vocab().items():
    if i in special: continue
    raw = bytes(byte[c] for c in text)
    if any(a <= ord(c) <= b for c in raw.decode("utf-8", "ignore") for a, b in RANGES) or any(raw[-n:] in starts for n in (1, 2)):
        bans[str(i)] = -100
json.dump(bans, open(sys.argv[2], "w"))
ids = tok.encode("Привет, мир! Ёлка — «кавычки», №5, 25 °C, emoji 😀🚀, café, → ✓ … code();").ids
print(len(bans), "banned; русский/эмодзи задеты:", [tok.id_to_token(i) for i in ids if str(i) in bans])
