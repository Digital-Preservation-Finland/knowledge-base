"""
This script reads JSON data object from standard input, formats the data \
based on the given template file and fills it with the formatted data. \
Formatted data is assinged to _f-postfixed variable with otherwise the same \
name as with unformatted data.


"""

from sys import argv, exit as sysexit

from json import load, dumps


if len(argv) < 2:
    print('Read JSON file from stdin and write it to a template.\n '\
        f'usage: {argv[0]} <template> < <JSON file>')
    sysexit(1)


with open(argv[1], "rt", encoding="UTF8") as template_file:
    template = template_file.read()

with open(0, "rt", encoding="UTF8") as input_json_data:
    input_json = load(input_json_data)


# --------------------------
# TEMPALTE SPECIFIC HANDLERS
# --------------------------

# CORPUS TEMPLATES
# ----------------

# Group errors by validator and version. Format file list.
if argv[1].endswith("corpus/validator.rst"):

    SECTION = "-" * (len(input_json["validator"]) + len(input_json["validatorVersion"][0]) + 1)
    input_json["error_group_f"] = \
        f'{input_json["validator"]} {input_json["validatorVersion"][0]}\n{SECTION}'


# Format file references and notes lists, and output example with RST-suited indents
elif argv[1].endswith("corpus/error.rst"):

    input_json["files_labels"] = "\n".join([".. _{}-{}-{}:".format(
        input_json["validator"], input_json["validatorVersion"][0],
        _file) for _file in input_json["files"]])

    input_json["file_f"] = "".join(
        [":ref:`{}`\n{}".format(x, "." * (len(x) + 7)) for x in input_json["files"]])  # One only

    input_json["outputExample_f"] = "   " + "\n   ".join(
        [x for x in input_json["outputExample"] for x in x.splitlines()])

    input_json["notes_f"] = "\n".join(list(input_json["notes"]))


# Replace empty string values with 'undetermined' for sanity in headings.
elif argv[1].endswith("corpus/format.rst"):

    input_json.update({"fileFormat_heading_f": "{}\n{}".format(
        input_json["fileFormat"],
        "=" * len(input_json["fileFormat"]))})


elif argv[1].endswith("corpus/file-format-version.rst"):

    HEADING = "{}".format(input_json["version"])
    input_json["fileFormatVersionHeading"] = "{}\n{}".format(HEADING, "-" * len(HEADING))


elif argv[1].endswith("corpus/file.rst"):

    try:
        input_json.update(
            {"location_heading_f": input_json["location"][0]["corpus"].split("/")[-1]})
    except IndexError:
        input_json.update({"location_heading_f": ":code:`file.@id`: " + input_json["@id"]})

    input_json.update({"location_level_f": "." * len(input_json["location_heading_f"])})

    try:
        input_json["links_f"] = ", ".join(["`{} <{}>`__".format(
            x, input_json["location"][0][x]) for x in input_json["location"][0]])
    except IndexError:
        input_json["links_f"] = ""

    if not "metadata" in input_json:
        input_json["metadata"] = []

    input_json["metadata_f"] = "\n   ".join(dumps(input_json["metadata"], indent=4).splitlines())


# SCHEMA TEMPLATES
# ----------------

# Apply JSON value formatting.
elif argv[1].endswith(".schema.rst"):

    input_json["index_f"] = dumps(input_json["index"])

    for prop in input_json["properties"]:
        if "enum" in input_json["properties"][prop]:
            input_json["properties"][prop]["enum_f"] = dumps(input_json["properties"][prop]["enum"])


# ARTICLE TEMPLATES
# -----------------

elif argv[1].endswith("article/error.template"):

    input_json.update(
        {"errorMessage": "\n".join([
            "="*(len(input_json["errorMessage"])),
            input_json["errorMessage"],
            "="*(len(input_json["errorMessage"]))
        ])}
    )

    input_json["validatorVersion_f"] = ", ".join(
        [x for x in input_json["validatorVersion"] if x != ""])

elif argv[1].endswith("article/analysis.template"):

    if not input_json["heading"]:
        input_json["heading"] = "Analysis"
    input_json.update({"heading_f": input_json["heading"] +
        "\n" + "="*(len(input_json["heading"]))})

    input_json.update({"analysis_f": "\n\n".join(input_json["analysis"])})

    input_json.update({"significantProperties_f": "\n\n".join(input_json["significantProperties"])})


elif argv[1].endswith("article/info.template"):

    LINES = []
    for output in input_json["outputExample"]:
        LINES += list(output.split("\n"))

    if LINES:
        input_json.update({"outputExample_f": "::\n\n\n\t" + '\n\t'.join(LINES)})
    else:
        input_json.update({"outputExample_f": ""})

    input_json.update({'notes_f': "\n\n".join(input_json["notes"])})


elif argv[1].endswith("article/file-list-file.template"):

    input_json["locations"] = []

    for entry in input_json["location"]:
        for name in entry:
            if name == "corpus":
                input_json["locations"].append( ":ref:`{} <{}>`".format(name, input_json["@id"]))
            elif name == "OPF":
                input_json["locations"].append("`{} <{}>`__".format(name, entry[name]))
            elif name == "request":
                input_json["locations"].append(":abbr:`{} ({})`".format(name, entry[name]))

    if input_json["wellFormed"] == "virtual":
        input_json["locations"].append(":ref:`{} <{}>`".format("corpus", input_json["@id"]))

    if len(input_json["locations"]) > 0:
        input_json["locations"] = ", ".join(input_json["locations"])
    else:
        input_json["locations"] = ""


elif argv[1].endswith("article/file-format.template"):

    input_json["specifications"] = ""
    if input_json["specification"]:
        input_json["specifications"] = ", ".join(["`{} <{}>`__".format(
            key, input_json["specification"][0][key]) for key in input_json["specification"][0]])


elif argv[1].endswith("article/repair.template"):

    input_json["heading_f"] = input_json["heading"] + "\n" + "="*(len(input_json["heading"]))
    if input_json["execution"]:
        input_json["execution_f"] = "``" + input_json["execution"] + "``"
    else:
        input_json["execution_f"] = input_json["execution"]

    input_json["effects_f"] = "\n\n".join(input_json["effects"])


elif argv[1].endswith("article/repair.grouping"):

    input_json["heading_f"] = "-" * (len(input_json["fileFormat"])) + \
        "\n" + input_json["fileFormat"] + "\n" + "-"*(len(input_json["fileFormat"]))


elif argv[1].endswith("article/repair.operation"):

    carte = {"migration": "Migrations", "repair":
        "File repairs", "": "Rest"}[input_json["operation"]]
    input_json["operation_f"] = "\n{1}\n{0}\n{1}".format(carte, len(carte) * "-")


print(template.format(**input_json), end="")
