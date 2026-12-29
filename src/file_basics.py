"""Safe demonstration of creating and reading a project text file."""

from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent / "sample_data"
project_dir.mkdir(exist_ok=True)
sample_file = project_dir / "project_notes.txt"

sample_file.write_text(
    "Project: Computing Fundamentals\n"
    "Topic: Basic file handling\n"
    "Purpose: Demonstrate creating and reading a text file.\n",
    encoding="utf-8"
)

print("File created:", sample_file.name)
print("File exists:", sample_file.exists())
print("\nFile contents:")
print(sample_file.read_text(encoding="utf-8"))
print("File size (bytes):", sample_file.stat().st_size)
