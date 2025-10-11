#!/bin/bash

# Make sure you export your default credentials when running this or leverage the `--profile` flag

username=$(aws ssm get-parameter --name "/dev/username" --query "Parameter.Value" --output text)
patch_days=$(aws ssm get-parameter --name "/dev/patch_days" --query "Parameter.Value" --output text)
default_key_secure_password=$(aws ssm get-parameter --name "/dev/password" --with-decryption --query "Parameter.Value" --output text)

printf "\n-------------------\n\n"

echo "Username: $username"
echo "Application Patch Days: $patch_days"
echo "Password (with default KMS key): $default_key_secure_password"

printf "\n-------------------\n\n"
