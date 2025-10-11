!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
! This will NOT work in the provided sandboxes !
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

I included the code in case you want to set up a recurring event in a different, external account to test with.
This method is not supported by us at this time.

High-level Steps:
- Import your ACM cert that was created using the command found in `generate-private-tls-cert.txt`
- Create the Lambda function with required environment variables and IAM roles
    -- IAM role permissions are included in this folder
- Create a recurring event in EventBridge however you want
    -- I suggest every few minutes to speed up testing