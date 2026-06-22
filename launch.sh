#!/bin/bash
clear

./trello-list.py --list report --file *json --reverse > report.html
open report.html

