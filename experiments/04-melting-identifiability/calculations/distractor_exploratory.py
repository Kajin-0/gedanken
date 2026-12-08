from fractions import Fraction as F
from datetime import datetime, timezone
from pathlib import Path
import sys
# Load identical locator and hinge routines, without rerunning frozen tests.
source=Path(__file__).with_name('kink_check.py').read_text()
exec(source[source.index('S = F(1)'):source.index('count=0;')].replace('@lru_cache(None)', '@lru_cache(None)')) if False else None
from functools import lru_cache
exec(source[source.index('S = F(1)'):source.index('count=0;')])
print('Python',sys.version.split()[0],'start UTC',datetime.now(timezone.utc).isoformat())
a,b=F(1,4),F(2,3)
for w in (F(1,8),F(1,32),F(1,128),F(1,512),F(1,2048)):
    def f(x): return hinge(x,a)+rounded(x,b,w)
    r=locate(f,F(1,16),False);t=locate(f,F(1,16),True)
    for lo,hi,*_ in (r,t): assert lo<=a<=hi and hi-lo<=F(1,16)
    print('w',str(w),'exact stage',r[2],'noisy stage',t[2],'exact calls',r[3],'noisy calls',t[3])
print('end UTC',datetime.now(timezone.utc).isoformat())
