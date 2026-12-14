#!/bin/bash

cd "$(dirname "${0}")/../.." || exit 1
test -d "database" || { echo "database/ not found" >&2 ; exit 1 ; }

helppi() {
	printf 'usage: %s <command> [<args>]

Available commands:

    error <validator> <error message>  Create error directory for validator and insert blank error object
    analysis <error directory>         Insert blank analysis object to error directory
    repair                             Insert blank repair object

Command arguments:

    validator                          Validator directory in database/solutions/
    error message                      Quoted text; "Error appears"
    error directory                    Path to error object directory: database/solutions/<validator>/<error dir>
	
' "$0" >&2
	exit 1
}

error_print() {
	echo "$1" >&2
	exit 1
}

mkerror_dir() {
	. ops/config
	errorDir=database/solutions/"${1}"/"$(error_dirname "${2}")"
	mkdir -p "${errorDir}" || exit 1
	echo "${errorDir}"
}

file_exists() {
	echo "File '$1' exists:" >&2
	cat "$1" >&2
	exit 1
}

test -z "$*" && helppi

while test -n "$*" ; do
case "$1" in
	"error")
		test -z "$2" && error_print "Missing validator"
		test -z "$3" && error_print "Missing error message"
		test -d "database/solutions/$2" || error_print "Not a directory: database/solutions/$2"

		errorDir=$(mkerror_dir "${2}" "${3}")
		echo "Warning: adding blank error" >&2 
		sh ops/kb/new.sh error > "${errorDir}/error"
		shift 3
		;;
		
	"analysis")
		test -d "$2" || error_print "Missing error directory"
		test -f "$2/analysis" && file_exists "$2/analysis"

		sh ops/kb/new.sh analysis > "$2"/analysis && \
			echo "Created blank analysis to $2/analysis" && cat "$2/analysis"
		shift 2
		;;

	"repair")
		sh ops/kb/new.sh repair >> database/repair.objects && \
			echo "Added blank repair object database/repair.objects" 
		shift
		;;

	*)
		helppi
		;;

esac
done
