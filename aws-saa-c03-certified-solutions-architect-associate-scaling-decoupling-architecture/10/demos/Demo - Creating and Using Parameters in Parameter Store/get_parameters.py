import boto3
from botocore.exceptions import ClientError

def get_parameter(name, with_decryption=False):
    """
    Fetch a parameter from AWS Systems Manager Parameter Store.
    Parameters:
        name (str): The name of the parameter to fetch.
        with_decryption (bool): Whether to decrypt the value (for SecureString).
    """
    ssm = boto3.client("ssm")
    try:
        response = ssm.get_parameter(
            Name=name,
            WithDecryption=with_decryption
        )
        return response["Parameter"]["Value"]
    except ClientError as e:
        print(f"Failed to get parameter {name}: {e}")
        return None

def get_parameters(name_list):
    """
    Fetch multiple parameters from AWS Systems Manager Parameter Store.
    Parameters:
        name_list (list): List of parameter names to fetch.
    """
    ssm = boto3.client("ssm")
    try:
        response = ssm.get_parameters(
            Names=name_list,
            WithDecryption=True  # SecureString parameters require decryption
        )
        parameters = {p["Name"]: p["Value"] for p in response["Parameters"]}
        invalid_params = response.get("InvalidParameters", [])
        if invalid_params:
            print(f"Invalid parameters: {invalid_params}")
        return parameters
    except ClientError as e:
        print(f"Failed to get parameters {name_list}: {e}")
        return None

def main():
    # Fetch the three specific parameters
    username_param = "/dev/username"
    patch_days_param = "/dev/application_patch_days"
    password_param = "/dev/password"

    # Fetch /dev/username (String)
    username = get_parameter(username_param, with_decryption=False)
    print(f"Username: {username}")

    # Fetch /dev/application_patch_days (StringList)
    patch_days = get_parameter(patch_days_param, with_decryption=False)
    if patch_days:
        patch_days_list = patch_days.split(",")  # Convert the StringList to Python list
        print(f"Patch Days: {patch_days_list}")

    # Fetch /dev/password (SecureString)
    password = get_parameter(password_param, with_decryption=True)
    print(f"Password: {password}")

if __name__ == "__main__":
    main()
