import csv

def clean_vcf(input_filepath, output_filepath):
    print(f"Reading from: {input_filepath}")
    print("Cleaning data...")
    
    # Track how many lines we process
    processed_count = 0
    
    with open(input_filepath, 'r') as infile, open(output_filepath, 'w', newline='') as outfile:
        # We will separate our cleaned data with tabs
        writer = csv.writer(outfile, delimiter='\t')
        
        for line in infile:
            # 1. Skip all metadata and header lines
            if line.startswith('#'):
                continue
            
            # 2. Split the tab-separated VCF line into a list
            columns = line.strip().split('\t')
            
            # 3. Ensure the line actually has the columns we need
            if len(columns) >= 5:
                chrom = columns[0]  # Chromosome
                pos = columns[1]    # Position
                ref = columns[3]    # Reference Base
                alt = columns[4]    # Alternate/Mutated Base
                
                # 4. Write only these 4 columns to our new file
                writer.writerow([chrom, pos, ref, alt])
                processed_count += 1

    print(f"Done! Extracted {processed_count} mutation records.")
    print(f"Clean data saved to: {output_filepath}")

# Run the function
if __name__ == "__main__":
    input_file = "clinvar.vcf"        # Ensure this matches your downloaded file name
    output_file = "clean_clinvar.tsv" # The file you will send to Hadoop
    
    clean_vcf(input_file, output_file)
