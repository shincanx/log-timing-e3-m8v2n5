import re,glob
p,=glob.glob('../i*/*')
open(f'../output/{p[9:-2]}out','w').write(str(sum(map(int,re.findall('took=(\d{1,30})ms',open(p).read())))))