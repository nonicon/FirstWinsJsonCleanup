# FirstWinsJsonCleanup

[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/nonicon/FirstWinsJsonCleanup/rank.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/nonicon/FirstWinsJsonCleanup/reward.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

A small, dependency-free entry for the JSON Cleanup Sprint. Running
`main.py` writes `entry.txt`, a self-contained Node.js 22 program that
reads a JSON array of records from stdin, keeps the first record for
each `id` (later duplicates are dropped even when their other fields
differ), sorts the surviving records by ascending numeric `id` —
negatives and large safe integers included — and writes the resulting
JSON array to stdout with every field preserved.

The program makes one pass over the input with a `Map` keyed by `id`,
then sorts the survivors, so it stays linearithmic on large inputs and
uses only the Node.js standard library.

## Usage

```sh
python3 main.py            # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
echo '[{"id":2,"name":"b"},{"id":1,"name":"a"},{"id":2,"name":"dup"}]' | node entry.txt
# [{"id":1,"name":"a"},{"id":2,"name":"b"}]
```

## License

MIT. See [LICENSE](LICENSE).
