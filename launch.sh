#!/bin/bash
clear

./trello_extract.py --list report --file *json --reverse > report.html
open report.html

