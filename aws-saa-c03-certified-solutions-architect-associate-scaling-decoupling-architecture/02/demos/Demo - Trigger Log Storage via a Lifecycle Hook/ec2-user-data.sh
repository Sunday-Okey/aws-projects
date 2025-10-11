#!/bin/bash

# Get the IMDSv2 token
TOKEN=$(curl -X PUT "http://169.254.169.254/latest/api/token" -H "X-aws-ec2-metadata-token-ttl-seconds: 21600")

# Define variables
BUCKET_NAME="REPLACE_ME" # TODO
LOG_FILE_1="/var/log/audit/audit.log"
LOG_FILE_2="/var/log/cloud-init-output.log"
REGION="us-east-1" # Change to your region

function get_target_state {
    echo $(curl -H "X-aws-ec2-metadata-token: $TOKEN" -s http://169.254.169.254/latest/meta-data/autoscaling/target-lifecycle-state)
}

function get_instance_id {
    echo $(curl -H "X-aws-ec2-metadata-token: $TOKEN" -s http://169.254.169.254/latest/meta-data/instance-id)
}

function complete_lifecycle_action {
    instance_id=$(get_instance_id)
    group_name='REPLACE_ME' # TODO
    region='us-east-1'

    echo $instance_id
    echo $region
    # TODO - Replace the hook name to match
    echo $(aws autoscaling complete-lifecycle-action \
        --lifecycle-hook-name REPLACE_ME \
        --auto-scaling-group-name $group_name \
        --lifecycle-action-result CONTINUE \
        --instance-id $instance_id \
        --region $region)
}

function main {
    while true; do
        target_state=$(get_target_state)
        if [ \"$target_state\" = \"InService\" ]; then
            # Zipping log files for storage and uploading to S3
            instance_id=$(get_instance_id)
            FILE_NAME="/home/ec2-user/${instance_id}-$(date +'%Y%m%d%H%M%S').zip"
            zip -r "${FILE_NAME}" $LOG_FILE_1 $LOG_FILE_2
            aws s3 cp $FILE_NAME s3://$BUCKET_NAME/$S3_KEY --region $REGION

            # Send callback
            complete_lifecycle_action
            break
        fi
        echo $target_state
        sleep 5
    done
}

main
