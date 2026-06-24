#!/bin/bash
clear

./trello_extract.py \
	--list done \
	--file *json \
	--reverse \
	--output html \
	> report.html

open report.html

#	--output xlsx \
