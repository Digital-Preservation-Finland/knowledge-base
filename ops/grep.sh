#!/bin/bash

cd "$(dirname "${0}")/.." || exit 1

thishelp () {
	echo " usage: $ ${0} [ --files | --errors ] <PATTERN>" >&2
	exit 1
}

test -n "${*}" || thishelp

oper="$1"
shift

for pattern in "${@}" ; do
	case "${oper}" in
		"-i" | "--files")
			jq -c . database/files/*/* | grep "${pattern}"
			;;

		"-e" | "--errors")
			jq -c . database/solutions/*/*/error | grep "${pattern}"
			;;

		"-a" | "--analyses")
			jq -c . database/solutions/*/*/analysis | grep "${pattern}"
			;;

		"-o" | "--format")
			jq -c . database/format.objects | grep "${pattern}"
			;;

		"*")
			thishelp
	esac
done
