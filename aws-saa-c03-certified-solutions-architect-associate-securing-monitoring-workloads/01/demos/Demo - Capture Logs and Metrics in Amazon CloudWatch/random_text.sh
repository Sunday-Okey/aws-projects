#!/bin/bash

# Ensure the log file exists
LOG_FILE="/opt/application.log"
touch $LOG_FILE

# Function to generate random text
generate_random_text() {
    # Generate a random string of 10 words
    RANDOM_TEXT=$(shuf -n 10 /usr/share/dict/words | tr '
' ' ')
    echo $RANDOM_TEXT
}

# Append random text to the log file in loop
x=1
while [ $x -le 5 ]; do
    echo "$(date "+%Y-%m-%d %H:%M:%S") - $(generate_random_text)" >>$LOG_FILE
    x=$(($x + 1))
done

# Output a confirmation message
echo "Random text has been appended to $LOG_FILE"
