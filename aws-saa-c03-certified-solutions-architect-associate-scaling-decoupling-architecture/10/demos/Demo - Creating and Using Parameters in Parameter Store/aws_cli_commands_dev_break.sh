#!/bin/bash

# MKE SURE TO RUN THIS WITH bash -x
# This will break and not work if you set up the parameter correctly.

printf "\n-------------------\n"
aws ssm get-parameter --name "/dev/custom_password" --with-decryption --query "Parameter.Value" --output text
