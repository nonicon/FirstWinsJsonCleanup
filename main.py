"""Emit the JSON cleanup program into the output directory.

The entry text is a self-contained Node.js 22 program: it reads a JSON
array of records from stdin, keeps the first record for each id, sorts
the survivors by ascending numeric id, and writes the resulting JSON
array to stdout with every field preserved.
"""

import os

ENTRY = """// Keep the first record for each id, then sort by ascending numeric id.
let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => {
  input += chunk;
});
process.stdin.on("end", () => {
  const records = JSON.parse(input);
  const firstById = new Map();
  for (const record of records) {
    // Later duplicates are dropped, even if their other fields differ.
    if (!firstById.has(record.id)) {
      firstById.set(record.id, record);
    }
  }
  const cleaned = [...firstById.values()];
  // Compare ids as numbers so negatives and large safe integers
  // order numerically, never as strings.
  cleaned.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
  process.stdout.write(JSON.stringify(cleaned) + "\\n");
});
"""


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
