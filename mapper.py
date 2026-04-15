#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()
    
    if not line or line.startswith('#'):
        continue
        
    columns = line.split('\t')
    
    # Check for exactly 4 columns (our clean TSV format)
    if len(columns) == 4:
        ref_base = columns[2] # Index 2 is the Reference Base
        alt_base = columns[3] # Index 3 is the Alternate Base
        
        if len(ref_base) == 1 and len(alt_base) == 1:
            print(f"{ref_base}->{alt_base}\t1")
