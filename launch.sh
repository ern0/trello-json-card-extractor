#!/bin/bash
clear

OUTPUT=report.html

rm -f $OUTPUT

./trello_extract.py \
	--list doing \
	--file *json \
	--reverse \
	--output html \
	> $OUTPUT

#	--output xlsx \

if [ -f $OUTPUT ]; then
	open $OUTPUT
fi
