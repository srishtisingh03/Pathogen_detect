import pandas as pd

virulence_genes = {
    "fimH",
    "iss",
    "iutA",
    "papC",
    "hlyA",
    "iroN"
}

amr_genes = {
    "blaCTX-M",
    "blaTEM",
    "tetA",
    "tetB",
    "sul1",
    "sul2"
}

with open("genes.txt") as f:
    genes = [line.strip() for line in f]

detected_vf = []
detected_amr = []

for gene in genes:

    if gene in virulence_genes:
        detected_vf.append(gene)

    if gene in amr_genes:
        detected_amr.append(gene)

score = len(detected_vf) * 2 + len(detected_amr)

if score >= 8:
    risk = "HIGH"
elif score >= 4:
    risk = "MEDIUM"
else:
    risk = "LOW"

print("=" * 40)
print("PATHOGENICITY REPORT")
print("=" * 40)

print(f"Virulence Genes : {len(detected_vf)}")
print(f"AMR Genes       : {len(detected_amr)}")
print(f"Pathogenicity Score : {score}/10")
print(f"Risk Level : {risk}")

print("\nVirulence Factors")
for g in detected_vf:
    print("-", g)

print("\nAMR Genes")
for g in detected_amr:
    print("-", g)

# Export CSV
df = pd.DataFrame({
    "Virulence_Genes": pd.Series(detected_vf),
    "AMR_Genes": pd.Series(detected_amr)
})

df.to_csv("pathogenicity_report.csv", index=False)

# Export text report
with open("report.txt", "w") as f:
    f.write("PATHOGENICITY REPORT\n")
    f.write(f"Virulence Genes: {len(detected_vf)}\n")
    f.write(f"AMR Genes: {len(detected_amr)}\n")
    f.write(f"Pathogenicity Score: {score}/10\n")
    f.write(f"Risk Level: {risk}\n")

print("\nCSV saved as pathogenicity_report.csv")
print("Report saved as report.txt")
