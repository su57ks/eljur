from parser import Parser, parse
from cache import save_multi_data
p = Parser()
r = p.week()
print(r)
print(parse(r))
m = parse(r)
save_multi_data(m)