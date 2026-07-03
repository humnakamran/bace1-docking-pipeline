import glob
import os
import pandas as pd

results = []
log_files = glob.glob('results/*_log.txt')

print(f"Found {len(log_files)} log files to parse...\n")

for log in log_files:
    name = os.path.basename(log).replace('_log.txt', '')
    score = None
    
    with open(log) as f:
        for line in f:
            tokens = line.strip().split()
            
            if tokens and tokens[0] == '1':
                try:
                    
                    score = float(tokens[1])
                    break
                except ValueError:
                     
                    
                    for t in tokens[1:]:
                        try:
                            score = float(t)
                            break
                        except ValueError:
                            continue
                if score is not None:
                    break

    if score is not None:
        results.append({'ligand': name, 'binding_affinity': score})
    else:
        print(f"Skipped (Could not find Mode 1 score): {log}")

if results:
    df = pd.DataFrame(results).sort_values('binding_affinity')
    df.to_csv('results/ranked_hits.csv', index=False)
    print("\n--- Top Hits Successfully Parsed! ---")
    print(df.to_string(index=False))
else:
    print("\nError: Still couldn't find numbers. Try running 'cat results/ligand_0_log.txt' to see what Vina output.")
