#!/bin/sh

## DESCRIPTION
#
# Come up with something to do 
# Pick one error randomly and advance it, or the next random one.

## ORDER
#
# Add missing analysis object
# Fill empty analysis
# Add or link repair for analysis

cd "$(dirname "${0}")/.." || exit 1

print_task () {

	echo "${1} ${2}"
	test -f "${2}" && jq . "${2}"
	#exit 0
}


fill_missing_analysis() {

	jq -e '.analysis[]' "${1}/analysis" > /dev/null && return 0
	print_task "Fill missing analysis for" "${1}/analysis"
	return 1	
}

add_solution() {

	jq -e '.repairs[]' "${1}/analysis" > /dev/null && return 0
	print_task "Come up with solution for" "${1}/analysis"
	return 1
}

bored() {

	while read -r dir ; do
		if test -e "${dir}/analysis" ; then
			fill_missing_analysis "${dir}" || continue
			add_solution "${dir}" || continue
		elif test -e "${dir}" ; then
			print_task "Create analysis for ${dir}"
		else
			sh ops/grep.sh --files "$(jq -er --arg id "${dir}" 'select(."@id"==$id)|."@id"' database/format.objects)" | jq -cr .location[]
			print_task "Generate file for format ${dir}"
		fi
	done	
}


tasks() {
	find database/solutions/*/* -type d
	jq -r '."@id"' database/format.objects
}

tasks | shuf -n 1 | bored
