from rdkit import Chem
from rdkit.Chem import AllChem

supplier = Chem.SDMolSupplier('ligand_library.sdf')
for i, mol in enumerate(supplier):
    if mol is None:
        continue                                   # skip unreadable entries
    mol = Chem.AddHs(mol)                           # add explicit hydrogens
    AllChem.EmbedMolecule(mol, randomSeed=42)        # generate 3D coordinates
    AllChem.MMFFOptimizeMolecule(mol)                # energy-minimize the structure
    Chem.MolToPDBFile(mol, f'ligand_{i}.pdb')        
