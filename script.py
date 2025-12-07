import csv
import os

CSV_FOLDER = "./"
OUTPUT_FILE = "relax_relations.txt"


def format_value(v: str) -> str:

    v = v.strip()
    if v == "":
        return "NULL"
    if v.upper() == "NULL":
        return "NULL"

    try:
        float(v)
        return v
    except ValueError:
        pass


    v = v.replace('"', '\\"')
    return f"\"{v}\""


def main():
    csv_files = sorted(f for f in os.listdir(CSV_FOLDER) if f.endswith(".csv"))

    with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
        first_relation = True

        for filename in csv_files:
            relname = filename.replace(".csv", "").upper()
            path = os.path.join(CSV_FOLDER, filename)

            with open(path, encoding="utf-8") as f:
                reader = csv.reader(f)
                try:
                    header = next(reader)
                except StopIteration:
                    continue

                if not first_relation:
                    out.write("\n")
                first_relation = False

                # Γραμμή: RELATION = { attr1 attr2 ...
                header_line = " ".join(h.strip() for h in header)
                out.write(f"{relname} = {{ {header_line}\n")

                # Κάθε tuple σε δική του γραμμή
                for row in reader:
                    values = " ".join(format_value(v) for v in row)
                    out.write(f"  {values}\n")

                out.write("}\n")

    print(f"Ok")


if __name__ == "__main__":
    main()
