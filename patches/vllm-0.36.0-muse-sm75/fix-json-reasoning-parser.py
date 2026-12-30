import sys
f=sys.argv[1]
t=open(f).read()
o='''        return self.is_reasoning_end(list(input_ids))
'''
n='''        size = len(input_ids)
        tail = [input_ids[i] for i in range(max(0, size - 64), size)]
        try:
            if "<atem:" not in self.model_tokenizer.decode(tail):
                return False
        except Exception:
            return False
        return self.is_reasoning_end(list(input_ids))
'''
assert t.count(o)==1
t=t.replace(o,n);compile(t,f,'exec');open(f,'w').write(t);print('patched')
