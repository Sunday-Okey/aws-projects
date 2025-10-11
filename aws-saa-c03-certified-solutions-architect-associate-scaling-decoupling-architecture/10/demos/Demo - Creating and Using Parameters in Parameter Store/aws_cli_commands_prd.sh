#!/bin/bash

# Either make sure you change your default permissions being used or leverage the `--profile` flag

username=$(aws ssm get-parameter --name "/prd/username" --query "Parameter.Value" --output text --profile cloud_user)
patch_days=$(aws ssm get-parameter --name "/prd/patch_days" --query "Parameter.Value" --output text --profile cloud_user)
custom_key_secure_password=$(aws ssm get-parameter --name "/prd/password" --with-decrypt --query "Parameter.Value" --output text --profile cloud_user)

printf "\n-------------------\n\n"

echo "Username: $username"
echo "Application Patch Days: $patch_days"
echo "Password [with custom KMS key]: $custom_key_secure_password"

printf "\n-------------------\n"
