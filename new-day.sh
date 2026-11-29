#!/usr/bin/env bash

cookie="$(<cookie.txt)"

if [ -z "$1" ]
then
    echo "Input day missing!"
else
    day=$(printf %02d "$1")
    cp -nv "template.py" "days/day$day.py"
    touch "files/example/day$day.txt"
    if [ ! -s "files/input/day$day.txt" ]
    then
        curl -f -A "Mozilla/5.0" --cookie "session=$cookie" \
            "https://adventofcode.com/2026/day/$1/input" > "files/input/day$day.txt"
    fi
fi
