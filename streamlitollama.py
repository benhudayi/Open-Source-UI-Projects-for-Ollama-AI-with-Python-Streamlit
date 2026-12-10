import streamlit as st  # UI Framework
import ollama           # Local LLM interaction
import io               # For capturing output
import sys              # For stdout redirection

st.title("Open Source UI for Ollama")

promt = st.text_area(label="Write your promt.")
button = st.button("Send")

if button:
    if promt:
        # We enter a 'while True' loop that will only break when valid code generated.
        while True:
            # Generate Code
            response = ollama.generate(model='llama3.1', prompt=promt + "\n Note: Output must have only Python code, do not add any other explanation.")
            print(response['response'])

            # Output Capture
            old_stout = sys.stdout
            sys.stdout = buffer = io.StringIO()

            # Clean the Code
            code = response['response'].replace("python", "").replace("''''", "")

            # Execute the code
            try:
                exec(code)
            except Exception as e:
                print(f"Error executing generated code: {e}")
            
            # Restore Output and Check Result
            sys.stdout = old_stout
            output = buffer.getvalue()

            # Decision Logic
            if "Error executing generated code" in output:
                promt = f"""
                The fallowing code has this error: {output}
                code: {code}
                """
                st.markdown(f'Code has Error, fixing... \n{response["response"]} \n {output}')
            else:
                st.markdown(f'Code is working well. \n{response["response"]} \n {output}')
                st.session_state["response"] = response["response"]
                break

# Q&A about the Code
question = st.text_area(label="Write your question.")
ask = st.button("ASK")

if ask:
    st.markdown(st.session_state["response"])

    promt = f"""
            Can you explain why we used this code
            "{question}"
            in the following code in very detailed step by step:
            {st.session_state["response"]}
            """
    answer = ollama.generate(model='llama3.1', prompt=promt)

    st.markdown(response["response"])

