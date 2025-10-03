import json

# Stap 1: inlezen van input.json
with open("input.json", "r") as f:
    data = json.load(f)

personeel = data["personeel"]
taken = data["taken"]

# Stap 2: bereken maximale belasting
max_belasting = personeel["max_fysieke_belasting"]
gekozen_taken = []
totaal_belasting = 0

for taak in taken:
    if totaal_belasting + taak["belasting"] <= max_belasting:
        gekozen_taken.append(taak)
        totaal_belasting += taak["belasting"]

# Stap 3: maak output (JSON)
output = {
    "personeel": personeel,
    "dagtaken": gekozen_taken,
    "totaal_belasting": totaal_belasting
}

with open("output.json", "w") as f:
    json.dump(output, f, indent=4)

print("Dagtakenlijst gegenereerd -> output.json")
