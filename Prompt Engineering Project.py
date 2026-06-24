# Prompt Engineering Project
# Refining Input Prompts for Better AI Outputs

def generate_response(prompt):
    """
    Simulated AI Response Generator
    """
    return f"AI Response for: {prompt}"

# User Input
user_query = input("Enter your query: ")

# Initial Prompt
prompt = f"Explain the following topic clearly: {user_query}"

# Generate Response
response = generate_response(prompt)

# Display Output
print("\nGenerated Response:")
print(response)

# Prompt Refinement Loop
while True:
    choice = input("\nDo you want to refine the prompt? (yes/no): ").lower()

    if choice == "yes":
        extra_context = input("Enter additional context: ")
        refined_prompt = prompt + " " + extra_context

        response = generate_response(refined_prompt)

        print("\nRefined Response:")
        print(response)

    else:
        print("\nFinal Output Generated Successfully.")
        break