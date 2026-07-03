# BACE1 Virtual Screening Pipeline

An automated computational drug discovery workflow designed to screen small molecule libraries against the **BACE1 (Beta-secretase 1)** receptor—a primary therapeutic target for Alzheimer's disease. This repository covers the entire pipeline, from raw ligand library processing and target receptor preparation to automated molecular docking and data collection.

---

## 🛠️ Tools & Technologies

* **Structure Preparation:** `RDKit` (handling chemical suppliers and SDF/SMILES properties) & `Open Babel` (converting structure geometries and formats).
* **Molecular Docking Engine:** `AutoDock Vina 1.2.x` (global optimization Monte Carlo algorithms for receptor-ligand binding).
* **Data Processing:** `Python` & `Pandas` (automated log token-parsing and ranking metrics).
* **User Interface:** `Streamlit` (interactive frontend dashboard to filter, sort, and explore screening leaderboard results).

---

## 📂 Project Structure

```text
├── receptor/             # Contains 4DJU receptor files (.pdb, .pdbqt)
├── ligands/              # Holds SDF datasets and prepared .pdbqt files
├── docking/              # Contains grid coordinates (config.txt)
├── results/              # Target directory for output poses and log files
├── parse_results.py      # Automated leaderboard parsing script
└── app.py                # Streamlit dashboard interface
