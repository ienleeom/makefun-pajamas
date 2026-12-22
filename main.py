import os, random
random.seed(42)  # deterministic
lines=['These are not pajamas, this is my all-day productivity uniform.', 'I dressed for success, success just happens to be horizontal.', 'Laundry day won, fashion accepted the terms.']
line=random.choice(lines)
print(line)
out=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(out,exist_ok=True)
open(os.path.join(out,'entry.txt'),'w',encoding='utf-8').write(line)
