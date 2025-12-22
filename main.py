import pandas as pd
from rapidfuzz import fuzz, process
from rich.console import Console
from rich.table import Table
import pyperclip

df = pd.read_excel("ChildData.xlsx", header=1)

total_records = len(df)

# Get unique team names
unique_names = df['Team Name'].unique()

# Fuzzy clustering to group similar names
groups = {}
threshold = 50  # Similarity threshold

for name in sorted(unique_names, key=len, reverse=True):  # Process longer names first
    found = False
    for key in groups:
        if fuzz.token_sort_ratio(name, key) > threshold:
            groups[key].append(name)
            found = True
            break
    if not found:
        groups[name] = [name]

# Choose the most frequent variant as the representative
name_counts = df['Team Name'].value_counts()
for rep in list(groups.keys()):
    variants = groups[rep]
    best = max(variants, key=lambda x: name_counts.get(x, 0))
    if best != rep:
        groups[best] = groups.pop(rep)

# Create mapping: map each variant to the representative (the key)
team_name_mapping = {}
for rep, variants in groups.items():
    for var in variants:
        team_name_mapping[var] = rep

df['Team Name'] = df['Team Name'].replace(team_name_mapping)

# Manual mapping for Area Incharge Name
incharge_mapping = {
    'Shakila': 'Shakila',
    'Shakeela': 'Shakila',
    'shakila': 'Shakila',
    'APi Ruksana': 'Ruksana',
    'Rukhsana Akhtar': 'Ruksana',
    'Rukhsaina': 'Ruksana',
    'Rhuksana kosar': 'Ruksana',
    'Rukhsana': 'Ruksana',
    'Ruksana': 'Ruksana',
    'Hafiz': 'Hafeez',
    'M hafeez': 'Hafeez',
    'Muhammad hafeez': 'Hafeez',
    'm hafeez': 'Hafeez',
    'Hafiaz': 'Hafeez',
    'Hafiza': 'Hafeez',
    'Hafeez': 'Hafeez',
    'M Haafeez': 'Hafeez',
    'Javaid Iqbal': 'Javaid Iqbal',
    'Javed Iqbal': 'Javaid Iqbal',
    'Javed iqbal': 'Javaid Iqbal',
    'Javed': 'Javaid Iqbal',
    'Aurangzab': 'Aurangzab'
}

df['Area Incharge Name'] = df['Area Incharge Name'].map(incharge_mapping).fillna('Other')

# Group by Team No and get the cleaned Team Name and record count
summary = df.groupby('Team No').agg({'Team Name': 'first', 'Team No': 'size'}).rename(columns={'Team No': 'Record Count'})

console = Console()

# Create table for summary
summary_table = Table(title="Team Summary")
summary_table.add_column("Team No", style="green", no_wrap=True)
summary_table.add_column("Team Name", style="blue")
summary_table.add_column("Record Count", style="red")

for idx, row in summary.iterrows():
    summary_table.add_row(str(idx), row['Team Name'], str(row['Record Count']))

console.print(summary_table)

# Count by Area Incharge Name
incharge_counts = df[df['Area Incharge Name'] != 'Other']['Area Incharge Name'].value_counts().sort_values(ascending=False)

# Create table for incharge
incharge_table = Table(title="Area Incharge Name Counts")
incharge_table.add_column("Name", style="cyan", no_wrap=True)
incharge_table.add_column("Count", style="magenta")

for name, count in incharge_counts.items():
    incharge_table.add_row(name, str(count))

console.print(incharge_table)

console.print(f"\n[bold yellow]Total number of records: {total_records}[/bold yellow]")

# Build plain text output for clipboard
output = "*Team Summary*\n"
for idx, row in summary.iterrows():
    output += f"Team {idx}: {row['Team Name']} ({row['Record Count']})\n"

output += "\n*Area Incharge Name Counts*\n"
for name, count in incharge_counts.items():
    output += f"- {name}: {count}\n"

output += f"\n*Total number of records: {total_records}*"

pyperclip.copy(output)
console.print("\n[green]Results copied to clipboard![/green]")
