#!/bin/sh

cd "$(dirname "${0}")/../.." || exit 1

cat docs/templates/datamodel/heading
python rst/preprocess.py docs/templates/datamodel/error.schema.rst < schemas/latest/error.schema.ld.json
python rst/preprocess.py docs/templates/datamodel/analysis.schema.rst < schemas/latest/analysis.schema.ld.json
python rst/preprocess.py docs/templates/datamodel/repair.schema.rst < schemas/latest/repair.schema.ld.json
python rst/preprocess.py docs/templates/datamodel/file.schema.rst < schemas/latest/file.schema.ld.json
python rst/preprocess.py docs/templates/datamodel/format.schema.rst < schemas/latest/format.schema.ld.json
