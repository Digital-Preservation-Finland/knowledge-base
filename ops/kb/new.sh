#!/bin/bash

cd "$(dirname "${0}")/../.." || exit 1
test -d "schemas" || { echo "schemas/ not found" >&2 ; exit 1 ; }

helppi() {
	printf "usage: %s <command>

Generate knowledge base object with @id from the latest schema.

Available commands to generate blank objects are:

    error
    analysis
    repair
    file
    format

" "$0">&2
	exit 1
}


test -z "$*" && helppi

while test -n "$*" ; do
case "$1" in
	"error")
		python py/make_object.py < schemas/latest/error.schema.ld.json | jq
		shift
		;;
		
	"analysis")
		python py/make_object.py < schemas/latest/analysis.schema.ld.json | jq
		shift 
		;;

	"repair")
		python py/make_object.py < schemas/latest/repair.schema.ld.json | jq
		shift
		;;

	"file")
		python py/make_object.py < schemas/latest/file.schema.ld.json | jq
		shift
		;;

	
	"format")
		python py/make_object.py < schemas/latest/format.schema.ld.json | jq
		shift
		;;

	*)
		helppi
		;;

esac
done
