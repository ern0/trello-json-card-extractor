#!/bin/bash
clear

./trello_extract.py --list done --file *json --reverse > report.html
