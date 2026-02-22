from colorama import Fore, Style, init

init(autoreset=True)

def add(x, y):
    x = input("Enter first number for adding: ")
    y = input("Enter second number")
    return x + y

def chatbot():
    print(f'{Fore.RED}WElcome to a conditional chatbot made by terrifiz studio')
    user_name = input(f"{Fore.GREEN}User please enter your beautiful name: ")
    print(f"{Fore.BLUE}{user_name} I have many features such as:")
    print(f"{Fore.YELLOW}1.Time")
    print(f"{Fore.YELLOW}1.Weather")
    print(f"{Fore.MAGENTA}3.Addition")
    user_feature = input("{user_name}Please enter the name of the feature: ").lower()
    if user_feature == "time":
        print("Its 6:07 pm")
    elif user_feature == "weather":
        print("ITs kinda hot...but also cold at night")
    elif user_feature == "Addition":
        add()
    else:
        return "What u asked for doesnt seem like a mentioned feature"
    
if __name__ == "__main__":
    chatbot()
    