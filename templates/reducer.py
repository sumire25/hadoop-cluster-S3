#!/usr/bin/env python3
import sys

current_key = None
current_sum = 0

# Print the complete CSV Header
print("idEleccion,Region_o_Nivel,idAgrupacionPolitica,AgrupacionPolitica,TotalVotos")

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
        
    try:
        # Separate the composite key from the value
        key, count = line.split('\t', 1)
        count = int(count)
    except ValueError:
        continue

    # Accumulate votes if the composite key matches
    if current_key == key:
        current_sum += count
    else:
        if current_key:
            # Print the 4-part key and the sum, naturally forming 5 CSV columns
            print(f"{current_key},{current_sum}")
        
        current_key = key
        current_sum = count

# Emit the final key in the pipeline
if current_key == key:
    print(f"{current_key},{current_sum}")
