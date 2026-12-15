
# ============================================================
# STEP 1: CREATE A DICTIONARY
# ============================================================

# faq_data is a variable.
#
# We are assigning a dictionary to this variable.
#
# Main dictionary:
# Key   = Customer's menu option (1, 2, 3...)
# Value = Another dictionary containing question and answer.
#
# This structure is called a NESTED DICTIONARY.
#
# Example:
# faq_data[1] gives the inner dictionary for option 1.
# faq_data[1]["question"] gives its question.
# faq_data[1]["answer"] gives its answer.
faq_data = {

    1: {
        "question": "How to place an order?",
        "answer": "Select a product, add it to your cart, and click Checkout."
    },

    2: {
        "question": "How to track my order?",
        "answer": "Go to My Orders and click Track Order."
    },

    3: {
        "question": "What are the payment methods?",
        "answer": "We accept UPI, Debit Cards, Credit Cards and Cash on Delivery."
    },

    4: {
        "question": "How many days for delivery?",
        "answer": "Your order will usually be delivered within 3 to 5 working days."
    },

    5: {
        "question": "What is your return policy?",
        "answer": "You can return eligible products within 7 days of delivery."
    },

    6: {
        "question": "How to cancel my order?",
        "answer": "Go to My Orders, select your order and click Cancel Order."
    },

    7: {
        "question": "How to get a refund?",
        "answer": "Your refund will be processed within 5 to 7 working days after approval."
    },

    8: {
        "question": "Do you provide customer support?",
        "answer": "Yes! Customer support is available from 9 AM to 6 PM."
    }

}

# ============================================================
# STEP 2: CREATE A WELCOME FUNCTION
# ============================================================

# def is a keyword used to define a function.
#
# welcome is the function name.
#
# Parentheses () indicate that this function does not
# require any arguments.
#
# This function displays the chatbot welcome message.
#
# IMPORTANT:
# Defining a function does not execute it.
# It executes only when we call welcome().

def welcome():

    print("\n====================================")
    print("       E-COMMERCE FAQ CHATBOT")
    print("====================================")

    print("Welcome! How can I help you today?")


# OUTPUT WHEN welcome() IS CALLED:
#
# ====================================
#        E-COMMERCE FAQ CHATBOT
# ====================================
# Welcome! How can I help you today?

# ============================================================
# STEP 3: CREATE A FUNCTION TO DISPLAY FAQ QUESTIONS
# ============================================================

# This function displays all questions from the dictionary.
#
# faq_data.items() returns both dictionary keys and values.
#
# Example:
# option receives the key.
# details receives the corresponding inner dictionary.
#
# The for loop executes once for every dictionary record.

def display_questions():

    print("\n========== FAQ MENU ==========")

    # faq_data.items() returns key-value pairs.
    #
    # FIRST ITERATION:
    # option = 1
    # details = {
    #     "question": "How to place an order?",
    #     "answer": "Select a product, add it to your cart, and click Checkout."
    # }
    #
    # SECOND ITERATION:
    # option = 2
    # details = {
    #     "question": "How to track my order?",
    #     "answer": "Go to My Orders and click Track Order."
    # }
    #
    # The same process continues for all 8 records.

    for option, details in faq_data.items():

        # option contains the dictionary key.
        # details contains the inner dictionary.
        #
        # details["question"] retrieves the question.
        #
        # FIRST ITERATION OUTPUT:
        # 1 . How to place an order?
        #
        # SECOND ITERATION OUTPUT:
        # 2 . How to track my order?

        print(option, ".", details["question"])

    # Display the exit option.
    # The customer can enter 0 to close the chatbot.

    print("0. Exit")

    print("==============================")

# ============================================================
# STEP 4: CREATE A FUNCTION TO DISPLAY THE SELECTED ANSWER
# ============================================================

# This function receives the customer's selected number.
#
# choice is a PARAMETER.
#
# Example:
# display_answer(2)
#
# When the function is called with argument 2,
# Python assigns:
#
# choice = 2
#
# The function checks whether the selected number
# exists as a key in the faq_data dictionary.

def display_answer(choice):
    # The 'in' operator checks whether a key exists.
    #
    # Suppose choice = 2.
    #
    # Python evaluates:
    # if 2 in faq_data:
    #
    # Because key 2 exists, the condition is True.
    #
    # If the customer enters 99, the condition is False.

    if choice in faq_data:
        # Retrieve the question from the nested dictionary.
        #
        # STEP 1: choice = 2
        # STEP 2: faq_data[choice] becomes faq_data[2]
        # STEP 3: Retrieve the inner dictionary.
        # STEP 4: ["question"] retrieves its question.
        #
        # VALUE ASSIGNED:
        # question = "How to track my order?"

        question = faq_data[choice]["question"]
        # Retrieve the answer from the nested dictionary.
        #
        # STEP 1: choice = 2
        # STEP 2: faq_data[choice] becomes faq_data[2]
        # STEP 3: Retrieve the inner dictionary.
        # STEP 4: ["answer"] retrieves its answer.
        #
        # VALUE ASSIGNED:
        # answer = "Go to My Orders and click Track Order."

        answer = faq_data[choice]["answer"]
        
        # Display the question stored in the question variable.

        print("\nYour Question:", question)

        # Display the answer stored in the answer variable.

        print("Chatbot Answer:", answer)
    else:

        # If the selected number is not available
        # in the dictionary, this block executes.

        print("\nInvalid choice! Please select a valid option.")
    
# ============================================================
# STEP 5: CREATE THE MAIN FUNCTION
# ============================================================

# main() is the main controlling function.
#
# It connects all the other functions.
#
# Program execution starts from this function
# when main() is called.

def main():
    # STEP 5.1: CALL THE WELCOME FUNCTION.
    #
    # Python executes welcome() and displays
    # the chatbot welcome message.

    welcome()
    
    while True:

        # STEP 5.3: DISPLAY ALL FAQ QUESTIONS.
        #
        # Python calls display_questions().
        # All dictionary questions are displayed.

        display_questions()
        
        
        # STEP 5.4: HANDLE CUSTOMER INPUT.
        #
        # try is used to handle possible errors.
        #
        # input() always returns a STRING.
        #
        # Suppose the customer enters 2.
        #
        # input() returns "2".
        #
        # int("2") converts the string into integer 2.
        #
        # The converted integer is assigned to choice.
        #
        # FINAL VALUE:
        # choice = 2
        
        try:

            choice = int(input("\nEnter your choice: "))

            # STEP 5.5: CHECK THE EXIT CONDITION.
            #
            # If the customer enters 0:
            #
            # choice = 0
            #
            # The condition becomes:
            # if 0 == 0
            #
            # TRUE: Display goodbye message and exit.
            # FALSE: Continue to display the selected answer.

            if choice == 0:

                print("\nThank you for visiting our store!")

                print("Have a nice day!")

                # break terminates the while loop.
                #
                # Once break executes, Python exits the loop.
                # The main() function then finishes.

                break
            # STEP 5.6: CALL THE ANSWER FUNCTION.
            #
            # Suppose the customer entered 2.
            #
            # choice = 2
            #
            # This statement becomes:
            # display_answer(2)
            #
            # Inside display_answer():
            # choice = 2
            #
            # The function retrieves the question and answer
            # from faq_data and displays them.

            display_answer(choice)
        except ValueError:

            # STEP 5.7: HANDLE INVALID INPUT.
            #
            # Suppose the customer enters "hello".
            #
            # Python attempts:
            # int("hello")
            #
            # This conversion is not possible.
            #
            # Python raises a ValueError.
            #
            # The except block catches that error and
            # displays the following message.
            #
            # The while loop continues running.

            print("\nPlease enter numbers only!")
# ============================================================
# STEP 6: PROGRAM EXECUTION
# ============================================================

# __name__ is a special Python variable.
#
# When we run this file directly:
#
# __name__ = "__main__"
#
# Therefore, the condition becomes True.
#
# Python calls main() and starts the chatbot.

if __name__ == "__main__":

    main()


"""
1. What is data validation?
Data validation means checking whether the data entered by a user is valid and acceptable before processing it.

For example, our chatbot asks:
choice = int(input("Enter your choice: "))

The customer is expected to enter a number between 0 and 8.

But what happens if the customer enters:
- 2 – Valid input.
- hello – Invalid data type.
- 99 – Invalid menu option.
- -5 – Invalid menu option.
- 2.5 – Invalid data type.
- Empty input – Invalid input.
We need to validate these inputs.

2. What validation do we currently have?
Our existing code has two types of validation.

Validation 1: Data type validation
try:
    choice = int(input("Enter your choice: "))
except ValueError:
    print("Please enter numbers only!")



This checks whether the entered value can be converted into an integer.

Example:
User input	Result
    2   	Valid
    5   	Valid
    hello	ValueError
    abc 	ValueError
    2.5 	ValueError
Empty input	ValueError

Validation 2: Menu option validation
if choice in faq_data:
    print("Valid option")
else:
    print("Invalid choice")



This checks whether the entered number exists as a key in the dictionary.
User input	Result
    1	    Valid
    2   	Valid
    8   	Valid
    9   	Invalid
    99  	Invalid
    -5  	Invalid
"""
