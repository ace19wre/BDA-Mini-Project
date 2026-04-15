#!/usr/bin/env python3
import sys

current_mutation = None
current_count = 0

# Read the sorted key-value pairs from the Mapper
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
        
    # Split the line into our mutation key and the count
    mutation, count = line.split('\t', 1)
    
    try:
        count = int(count)
    except ValueError:
        continue

    # If we are still looking at the same mutation type, keep adding
    if current_mutation == mutation:
        current_count += count
    else:
        # If the mutation type changes, print the total for the previous one
        if current_mutation:
            print(f"{current_mutation}\t{current_count}")
        current_mutation = mutation
        current_count = count

# Don't forget to print the very last mutation type in the file!
if current_mutation:
    print(f"{current_mutation}\t{current_count}")
