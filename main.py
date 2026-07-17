import fitz
import re
import json


def extract_headings(pdf_path):
    pdf = fitz.open(pdf_path)
    headings = []

    for page in pdf:
        text = page.get_text()
        lines = text.split("\n")

        for line in lines:
            line = line.strip()

            if re.match(r'^\d+(\.\d+)*\.?\s', line):
                headings.append(line)

    return headings

def get_all_lines(pdf_path):
    pdf = fitz.open(pdf_path)
    lines = []

    for page in pdf:
        text = page.get_text()

        for line in text.split("\n"):
            line = line.strip()

            if line:
                lines.append(line)

    return lines

def extract_sections(lines):

    sections = {}

    current_heading = None

    for line in lines:

        if re.match(r'^\d+(\.\d+)*\.?\s', line):

            current_heading = line
            sections[current_heading] = []

        elif current_heading:

            sections[current_heading].append(line)

    return sections

def build_tree(headings, sections):

    heading_data = []
    section_lookup = {}
    for heading in headings:

        number = heading.split()[0].rstrip(".")
        level = len(number.split("."))

        parts = heading.split(maxsplit=1)
        title = parts[1] if len(parts) > 1 else ""

        heading_data.append({
    "number": number,
    "title": title,
    "level": level,
    "content": "",
    "children": []
})
        section_lookup[heading] = heading_data[-1]
    for heading, content in sections.items():

        if heading in section_lookup:
            section_lookup[heading]["content"] = "\n".join(content)
    stack = []
    tree = []

    for item in heading_data:

        while stack and stack[-1]["level"] >= item["level"]:
            stack.pop()

        if stack:
            stack[-1]["children"].append(item)
        else:
            tree.append(item)

        stack.append(item)

    return tree

def parse_pdf(pdf_path):

    lines = get_all_lines(pdf_path)

    headings = extract_headings(pdf_path)

    sections = extract_sections(lines)

    tree = build_tree(headings, sections)

    remove_level(tree)

    return tree

def remove_level(nodes):
    for node in nodes:
        node.pop("level", None)
        remove_level(node["children"])

def flatten_tree(tree):

    flat = {}

    def dfs(nodes):

        for node in nodes:

            flat[node["number"]] = node

            dfs(node["children"])

    dfs(tree)

    return flat

def compare_versions(v1, v2):

    added = []
    removed = []
    modified = []

    # Added & Modified
    for number in v2:

        if number not in v1:
            added.append(number)

        else:
            if (
    v1[number]["title"] != v2[number]["title"] or
    v1[number]["content"] != v2[number]["content"]):
                modified.append(number)

    # Removed
    for number in v1:

        if number not in v2:
            removed.append(number)

    return added, removed, modified

v1_tree = parse_pdf("ct200_manual.pdf")
v2_tree = parse_pdf("ct200_manual_v2.pdf")

v1 = flatten_tree(v1_tree)
v2 = flatten_tree(v2_tree)

added, removed, modified = compare_versions(v1, v2)

comparison = {
    "added": [
        {
            "number": num,
            "title": v2[num]["title"]
        }
        for num in added
    ],
    "removed": [
        {
            "number": num,
            "title": v1[num]["title"]
        }
        for num in removed
    ],
    "modified": [
        {
            "number": num,
            "title": v2[num]["title"]
        }
        for num in modified
    ]
}

with open("v1_output.json", "w") as file:
    json.dump(v1_tree, file, indent=4)

with open("v2_output.json", "w") as file:
    json.dump(v2_tree, file, indent=4)

with open("comparison.json", "w") as file:
    json.dump(comparison, file, indent=4)

print("Both manuals parsed successfully!")

print("\nAdded Sections")
print("----------------")
for sec in added:
    print(sec, "-", v2[sec]["title"])

print("\nRemoved Sections")
print("----------------")
for sec in removed:
    print(sec, "-", v1[sec]["title"])

print("\nModified Sections")
print("----------------")
for sec in modified:
    print(sec, "-", v2[sec]["title"])