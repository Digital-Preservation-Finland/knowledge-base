#!/bin/sh

# Write image data to file.

cd "$(dirname "${0}")/../.." || exit 1

dot -Tpng docs/graphs/datamodel.dot > docs/graphs/datamodel.dot.png
dot -Tpng docs/graphs/process.dot > docs/graphs/process.dot.png
