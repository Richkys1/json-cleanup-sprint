"""Write the JSON cleanup program (the judged entry text) to /output."""

import os

ENTRY = """// JSON cleanup: keep the first record for each id, then sort by id.
// Reads a JSON array from stdin, writes the survivors to stdout as
// JSON with every field preserved; [] in gives [] out.
const chunks = [];
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => chunks.push(chunk));
process.stdin.on("end", () => {
  const records = JSON.parse(chunks.join(""));

  // One pass: the first record seen for an id wins; later duplicates
  // are dropped whatever their other fields say.
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }

  // Compare ids numerically, never as strings and never by
  // subtraction, so negatives and large safe integers order right.
  const cleaned = [...firstById.values()].sort(
    (a, b) => (a.id > b.id) - (a.id < b.id)
  );

  process.stdout.write(JSON.stringify(cleaned) + "\\n");
});
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
