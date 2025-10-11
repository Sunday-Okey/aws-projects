#!/bin/bash

# Restart the httpd service
systemctl restart httpd

# Capture the output (including any errors) of the systemctl command
output=$(systemctl restart httpd 2>&1)

# Get the current timestamp
timestamp=$(date +"%Y-%m-%d %H:%M:%S")

# Log the timestamp and output to the log file
echo "$timestamp: $output" >>/tmp/command_output.log

# Check the status of httpd and log it
status=$(systemctl status httpd 2>&1)
echo "$timestamp: Httpd Status: $status" >>/tmp/command_output.log

# Custom line to verify this works
printf "\nHello Pluralsight!\n" >>/tmp/command_output.log

# Optionally, exit with the status code of the systemctl command
exit $?
