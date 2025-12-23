from rich.console import Console
from rich.table import Table
from scr.scripts.data_processing import load_data, process_team_names, get_team_summary, process_incharge_names, get_incharge_counts, get_total_records
from scr.scripts.output_utils import format_team_summary, format_incharge_counts, copy_to_clipboard

def display_menu():
    print("Select an option:")
    print("1. Generate Team Summary")
    print("2. Generate Area Incharge Counts")
    print("3. Generate Both")
    print("4. Exit")

def main():
    console = Console()
    df = load_data()
    df = process_team_names(df)
    df = process_incharge_names(df)
    total_records = get_total_records(df)

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()
        if choice == '1':
            summary = get_team_summary(df)
            # Display table
            summary_table = Table(title="Team Summary")
            summary_table.add_column("Team No", style="green", no_wrap=True)
            summary_table.add_column("Team Name", style="blue")
            summary_table.add_column("Record Count", style="red")
            for idx, row in summary.iterrows():
                summary_table.add_row(str(idx), row['Team Name'], str(row['Record Count']))
            console.print(summary_table)
            # Copy to clipboard
            output = format_team_summary(summary)
            copy_to_clipboard(output)
            console.print("\n[green]Team Summary copied to clipboard![/green]")
        elif choice == '2':
            incharge_counts = get_incharge_counts(df)
            # Display table
            incharge_table = Table(title="Area Incharge Name Counts")
            incharge_table.add_column("Name", style="cyan", no_wrap=True)
            incharge_table.add_column("Count", style="magenta")
            for name, count in incharge_counts.items():
                incharge_table.add_row(name, str(count))
            console.print(incharge_table)
            console.print(f"\n[bold yellow]Total number of records: {total_records}[/bold yellow]")
            # Copy to clipboard
            output = format_incharge_counts(incharge_counts, total_records)
            copy_to_clipboard(output)
            console.print("\n[green]Incharge Counts copied to clipboard![/green]")
        elif choice == '3':
            summary = get_team_summary(df)
            incharge_counts = get_incharge_counts(df)
            # Display tables
            summary_table = Table(title="Team Summary")
            summary_table.add_column("Team No", style="green", no_wrap=True)
            summary_table.add_column("Team Name", style="blue")
            summary_table.add_column("Record Count", style="red")
            for idx, row in summary.iterrows():
                summary_table.add_row(str(idx), row['Team Name'], str(row['Record Count']))
            console.print(summary_table)
            incharge_table = Table(title="Area Incharge Name Counts")
            incharge_table.add_column("Name", style="cyan", no_wrap=True)
            incharge_table.add_column("Count", style="magenta")
            for name, count in incharge_counts.items():
                incharge_table.add_row(name, str(count))
            console.print(incharge_table)
            console.print(f"\n[bold yellow]Total number of records: {total_records}[/bold yellow]")
            # Copy to clipboard
            output = format_team_summary(summary) + "\n\n" + format_incharge_counts(incharge_counts, total_records)
            copy_to_clipboard(output)
            console.print("\n[green]Both summaries copied to clipboard![/green]")
        elif choice == '4':
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
