import pyperclip

def format_team_summary(summary):
    output = "```\n*Team Summary*\n"
    width = 50
    for idx, row in summary.iterrows():
        name = str(row['Team Name'])
        count_str = str(row['Record Count'])
        line = f"Team {idx}: {name}"
        spaces_len = width - len(line) - len(count_str)
        spaces = ' ' * max(0, spaces_len)
        output += f"{line}{spaces}{count_str}\n"
    output += "```"
    return output

def format_incharge_counts(incharge_counts, total_records):
    output = "```\n*Area Incharge Name Counts*\n"
    for name, count in incharge_counts.items():
        output += f"* {name}: {count}\n"
    output += f"\n*Total number of records: {total_records}*\n```"
    return output

def copy_to_clipboard(text):
    pyperclip.copy(text)