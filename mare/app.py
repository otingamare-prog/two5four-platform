import streamlit as st
from rdkit import Chem
from rdkit.Chem import Descriptors
import random

st.set_page_config(page_title="MARE.ai", layout="wide")
st.title("🧬 MARE.ai")
st.markdown("**Symmetry-First Molecular Design**")

mode = st.sidebar.selectbox(
    "Mode",
    ["General", "Regenerative Medicine", "Catalysis", "Industrial Materials", "Nanotechnology"]
)

prompt = st.text_area("Describe the molecule or material you need", height=100)

def analyze(smiles):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return None
    chiral = len(Chem.FindMolChiralCenters(mol, includeUnassigned=True))
    pg = "C1 (Chiral)" if chiral > 0 else ("D6h" if "c1ccccc1" in smiles.lower() else "C2v")
    return {
        "smiles": smiles,
        "point_group": pg,
        "chiral": chiral,
        "qed": round(Descriptors.qed(mol), 3),
        "mw": round(Descriptors.MolWt(mol), 2)
    }

if st.button("Generate Candidates", type="primary"):
    scaffolds = [
        'c1ccccc1', 'c1ccncc1', 'CC(=O)Nc1ccc(O)cc1',
        'c1ccc2c(c1)nc3ccccc23', 'OCC(O)CO', 'NC1CCNCC1'
    ]
    
    results = []
    for _ in range(6):
        data = analyze(random.choice(scaffolds))
        if data:
            data["score"] = round(data["qed"] * 0.65 + (0.35 if data["chiral"] > 0 else 0), 3)
            results.append(data)
    
    results = sorted(results, key=lambda x: x["score"], reverse=True)[:5]
    
    for i, m in enumerate(results, 1):
        st.markdown(f"**Candidate {i}** — Score: {m['score']}")
        st.write(f"Point Group: {m['point_group']} | Chiral: {m['chiral']}")
        st.write(f"QED: {m['qed']} | MW: {m['mw']}")
        st.code(m["smiles"])
        st.divider()
