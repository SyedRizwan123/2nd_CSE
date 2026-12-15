# ============================================================
# PROJECT NAME: E-COMMERCE FAQ CHATBOT
# ============================================================
#
# PYTHON CONCEPTS:
# 1. Dictionary
# 2. Nested Dictionary
# 3. Functions
# 4. Function Parameters and Arguments
# 5. For Loop
# 6. While Loop
# 7. If-Else Conditions
# 8. User Input
# 9. Type Conversion
# 10. Exception Handling (try-except)
#
# PROJECT DESCRIPTION:
# This is a simple E-Commerce FAQ Chatbot.
# Customers can select a question using numbers such as
# 1, 2, 3, 4, etc.
#
# The chatbot searches for the selected number in a
# dictionary and displays the corresponding answer.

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

faq_data ={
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

# DICTIONARY VALUE EXPLANATION:
#
# faq_data[1]
# Output: {
#     "question": "How to place an order?",
#     "answer": "Select a product, add it to your cart, and click Checkout."
# }
#
# faq_data[2]["question"]
# Output: How to track my order?
#
# faq_data[2]["answer"]
# Output: Go to My Orders and click Track Order.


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
    
        # STEP 5.2: START THE WHILE LOOP.
        #
        # True is a Boolean value.
        # Because the condition is always True,
        # the loop continues until break is executed.
        #
        # This allows customers to select multiple questions.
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
