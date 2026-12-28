"""
This script reads JSON data object from standard input, formats the data \
based on the given template file and fills it with the formatted data. \
Formatted data is assinged to _f-postfixed variable with otherwise the same \
name as with unformatted data.

See:
    docs/templates/corpus/README.rst
    docs/templates/article/README.rst
    docs/templates/datamodel/README.rst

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


def he(heading, level):
    """Return heading with level."""
    heading_f = heading + "\n" + hl(heading, level)
    return f'{heading_f}'

def hl(heading, level, padding=0):
    """Format level."""
    return level * (len(heading) + padding)


# --------------------------
# TEMPLATE SPECIFIC HANDLERS
# --------------------------

# CORPUS TEMPLATES
# ----------------
# See docs/templates/corpus/README.rst

if argv[1].endswith("corpus/validator.rst"):

    SECTION = hl(f'{input_json["validator"]} {input_json["validatorVersion"][0]}', '-')
    input_json["error_group_f"] = \
        f'{input_json["validator"]} {input_json["validatorVersion"][0]}\n{SECTION}'


elif argv[1].endswith("corpus/error.rst"):

    input_json["files_labels"] = "\n".join([
        f'.. _{input_json["validator"]}-{input_json["validatorVersion"][0]}-{_file}:'
            for _file in input_json["files"]])

    input_json["file_f"] = he(f':ref:`{input_json["files"][0]}`', '.')
    input_json["outputExample_f"] = "   " + "\n   ".join(
        [x for x in input_json["outputExample"] for x in x.splitlines()])

    input_json["notes_f"] = "\n".join(list(input_json["notes"]))


elif argv[1].endswith("corpus/format.rst"):

    input_json.update({"fileFormat_heading_f": he(input_json["fileFormat"], "=")})


elif argv[1].endswith("corpus/file-format-version.rst"):

    # Version probably should not be None but one of the (:un..)s
    input_json["fileFormatVersionHeading"] = he(str(input_json["version"]), "-")


elif argv[1].endswith("corpus/file.rst"):

    try:
        input_json.update(
            {"location_heading_f": input_json["location"][0]["corpus"].split("/")[-1]})
    except IndexError:
        input_json.update({"location_heading_f": f':code:`file.@id`: {input_json["@id"]}'})

    input_json.update({"location_level_f": hl(input_json["location_heading_f"], '.')})

    try:
        input_json["links_f"] = ", ".join([f'`{x} <{input_json["location"][0][x]}>`__'
            for x in input_json["location"][0]])
    except IndexError:
        input_json["links_f"] = ""

    if not "metadata" in input_json:
        input_json["metadata"] = []

    input_json["metadata_f"] = "\n   ".join(dumps(input_json["metadata"], indent=4).splitlines())


# SCHEMA TEMPLATES
# ----------------
# See docs/templates/datamodel/README.rst

elif argv[1].endswith(".schema.rst"):

    input_json["index_f"] = dumps(input_json["index"])

    for prop in input_json["properties"]:
        if "enum" in input_json["properties"][prop]:
            input_json["properties"][prop]["enum_f"] = dumps(input_json["properties"][prop]["enum"])


# ARTICLE TEMPLATES
# -----------------
# See docs/templates/article/README.rst

elif argv[1].endswith("article/error.template"):

    input_json.update(
        {"errorMessage": "\n".join([
            hl(input_json["errorMessage"], "="),
            he(input_json["errorMessage"], "="),
        ])}
    )

    input_json["validatorVersion_f"] = ", ".join(
        [x for x in input_json["validatorVersion"] if x != ""])

elif argv[1].endswith("article/analysis.template"):

    if not input_json["heading"]:
        input_json["heading"] = "Analysis"

    input_json.update({"heading_f": he(input_json["heading"], "=")})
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
                input_json["locations"].append(f':ref:`{name} <{input_json["@id"]}>`')
            elif name == "OPF":
                input_json["locations"].append(f'`{name} <{entry[name]}>`__')
            elif name == "request":
                input_json["locations"].append(f':abbr:`{name} ({entry[name]})`')

    if input_json["wellFormed"] == "virtual":
        input_json["locations"].append(f':ref:`corpus <{input_json["@id"]}>`')

    if len(input_json["locations"]) > 0:
        input_json["locations"] = ", ".join(input_json["locations"])
    else:
        input_json["locations"] = ""


elif argv[1].endswith("article/file-format.template"):

    input_json["specifications"] = ""
    if input_json["specification"]:
        input_json["specifications"] = ", ".join([
            f'`{key} <{input_json["specification"][0][key]}>`__'
                for key in input_json["specification"][0]])


elif argv[1].endswith("article/repair.template"):

    input_json["heading_f"] = he(input_json["heading"], "=")

    if input_json["execution"]:
        input_json["execution_f"] = f'``{input_json["execution"]}``'
    else:
        input_json["execution_f"] = input_json["execution"]

    input_json["effects_f"] = "\n\n".join(input_json["effects"])


elif argv[1].endswith("article/repair.grouping"):

    input_json["heading_f"] = hl(input_json["fileFormat"], '-') + he(input_json["fileFormat"], '-')


elif argv[1].endswith("article/repair.operation"):

    carte = {
        "migration": "Migrations",
        "repair": "File repairs",
        "": "Rest"}

    select = carte[input_json["operation"]]
    select_l = len(select) * "-"

    input_json["operation_f"] = f'\n{select_l}\n{select}\n{select_l}'

elif argv[1].endswith("templates/docs/validator.subheading"):

    input_json["subheading_f"] = "{}\n{}".format(
        input_json["validator"],
        "-" * len(input_json["validator"]))

return input_json


print(template.format(**input_json), end="")
