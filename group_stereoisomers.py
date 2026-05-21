# Copyright (c) 2026 Samuel Plamondon

import pandas as pd
from rdkit import Chem

def canonicalize(smi, incl_stereo = True):
    
    """
    smi: a valid SMILES string
    incl_stereo: whether to include stereochemistry in the output SMILES or not
        (default: True)
    returns: canon_smi (string), the RDKit-canonicalized version of "smi"
    """
    
    mol = Chem.MolFromSmiles(smi)
    canon_smi = Chem.MolToSmiles(mol, isomericSmiles = incl_stereo)
    
    return canon_smi

in_file = input("\nEnter the name of the input CSV file (with extension): ")
out_file = input("\nEnter the name of the output CSV file (with extension): ")
smiles_col = input(
    "\nEnter the header of the column containing the SMILES strings: ")

# The input file CSV file must have a column containing the SMILES strings of
# the compounds to be sorted. Other columns may optionally be present and
# their contents will be retained in the output file.

df_in = pd.read_csv(in_file, dtype = str, keep_default_na = False)

cols = list(df_in.columns.values)
n_cols = len(cols)
n_rows = len(df_in[smiles_col])
used_i_set = set()
canon_list = []
rac_list = []
reordered = []
reordered_dict = {}

for x in cols:
    
    reordered.append([])

for x in df_in[smiles_col]:
    
    canon_list.append(canonicalize(x))
    rac_list.append(canonicalize(x, incl_stereo = False))

for i in range(n_rows):
    
    if i not in used_i_set:
        
        used_i_set.add(i)
        
        for j in range(n_cols):
            
            if cols[j] == smiles_col:
                
                reordered[j].append(canon_list[i])
            
            else:
                
                reordered[j].append(df_in[cols[j]][i])
        
        for j in range(n_rows):
            
            if j not in used_i_set:
                
                if rac_list[i] == rac_list[j]:
                    
                    used_i_set.add(j)
                    
                    for k in range(n_cols):
                        
                        if cols[k] == smiles_col:
                            
                            reordered[k].append(canon_list[j])
                        
                        else:
                            
                            reordered[k].append(df_in[cols[k]][j])

for i in range(n_cols):
    
    reordered_dict[cols[i]] = reordered[i]

df_out = pd.DataFrame(reordered_dict)

df_out.to_csv(out_file, index = False)
