from pdbfixer import PDBFixer
from openmm.app import PDBFile

fixer = PDBFixer(filename='4DJU.pdb')

fixer.removeHeterogens()
fixer.findMissingResidues()
fixer.findMissingAtoms()
fixer.addMissingAtoms()

with open('4DJU_clean.pdb', 'w') as f:
    PDBFile.writeFile(fixer.topology, fixer.positions, f)	
