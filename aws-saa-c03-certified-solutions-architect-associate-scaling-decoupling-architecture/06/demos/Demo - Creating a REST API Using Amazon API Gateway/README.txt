###########
# AWS CLI #
###########

> Make sure you have configured your AWS CLI credentials
aws configure


##################
# CLOUDFORMATION #
##################

> Deploy the CFN template
aws cloudformation deploy \
  --template-file template.yml \
  --stack-name QuoteLambdaStack \
  --capabilities CAPABILITY_NAMED_IAM \
  --region us-east-1
