from menu import OPERATIONS

def inputs_num(prompt: str, max_trials: int = 5) -> int:
    """
    `input_num` prompts the user to enter a number and returns the user response if t is valid.

    Args:
        prompt: (str) - The message displayed to the user before requesting user input
        max_trials: (int, optional) - The number of times the program will attempt user input. If the number of trials
    """
    #max_trials: int = 5
    for _ in range(max_trials):
        response: str = input("Enter a number: ")
        if response.isdigit():
            return int(response)
        else:
            print("user response is not valid. Please try again")
            exit()
        #if not response.isdigit():
        #    print("user response is invalid.please try again")
        #    continue
        #return int(response)
    
    #num: int = int(response)
    #print(num)
    #pass
    print(f"user failed to input a valid option after {max_trials} trials.")

def input_operation( max_trials: int = 5) -> tuple[int, str]:
    """
    `input_operation` prompts the user to enter a number and returns the user response if it is valid an also within the operations menu

    Args:
        max_trials: (int) The number of times he is allowed to enter an invalid request before the code exits. Default set to 5.
    
    Returns:
        tuple[int, str] - A tuple containing the index and the corresponding operation.
    """
    for _ in range(max_trials):
        response: int = inputs_num("select an operation")
        if 1 <= response <= len(OPERATIONS):
            idx: int = response - 1
            return idx, OPERATIONS[idx]
        else:
            print("user response is not valid. Please try again")
            exit()
        #if not response.isdigit():
        #    print("user response is invalid.please try again")
        #    continue
        #return int(response)
    
    #num: int = int(response)
    #print(num)
    #pass
    print(f"user failed to input a valid option after {max_trials} trials.")


def input_floats(prompt: str, max_trials: int = 5) -> float:
    for _ in range(max_trials):
        response: str = input(prompt)
        response = response.replace("," , "")
        response_raw: str = response.replace(".", "")
        response_raw: str = response_raw.replace("-", "")
        if response_raw.isdigit():
            return float(response)
        else:
            print("not valid")
        return 0.0

if __name__ == "__main__":
    #value = input_floats("Enter a number: ")
    #print(value.isdigit())
    #print(value.isnumeric())
    input_operation()