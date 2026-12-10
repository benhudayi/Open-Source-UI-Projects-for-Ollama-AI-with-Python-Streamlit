<img width="820" height="492" alt="wwwwwEkran görüntüsü 2026-12-10 123425" src="https://github.com/user-attachments/assets/52eff404-3b78-488a-ad69-fc36398235f2" />

# Open Source UI Project for Ollama AI with Python Streamlit

A community-driven collection of Python Streamlit interfaces powered by
[Ollama](https://ollama.com/). Explore local AI, practice Python, build
useful interfaces, and contribute your own projects.

> **Project status:** Early-stage community project. Contributions,
> ideas, bug reports, and beginner-friendly improvements are welcome.

## What is this project?

This repository aims to bring together small, practical UI projects that
connect Python applications to locally running language models through
Ollama.

The goals are to:

-   **Learn Python:** practise Python through understandable, hands-on
    projects.
-   **Explore local AI:** experiment with open models running through
    Ollama.
-   **Build interfaces:** create simple AI applications with Streamlit.
-   **Collaborate:** share projects, improve existing examples, report
    bugs, and contribute code.

## Current example: Ollama Python Code Generator

The first example is a Streamlit application that:

1.  Accepts a prompt from the user.
2.  Sends the prompt to the locally installed `llama3.1` model through
    Ollama.
3.  Displays the model's generated Python code and captured output.
4.  Provides a question area intended to explain the generated code.

The current example is a learning prototype. Review the **Security
notice** and **Known prototype limitations** before using or extending
it.

## Requirements

Before running a project, install:

-   **Python 3.10 or newer**
-   **Ollama**
-   The **Llama 3.1** model (`llama3.1`)
-   The Python packages listed in `requirements.txt`

The model download can be several gigabytes. Available memory, GPU
support, and hardware affect performance.

## 1. Install Ollama

Download Ollama from its official website:

**https://ollama.com/download**

Choose the installer for your operating system.

### Windows

1.  Open the official download page.
2.  Download the Windows installer.
3.  Run the installer and follow the instructions.
4.  Open a new Command Prompt or PowerShell window.
5.  Check that Ollama is available:

``` powershell
ollama --version
```

Ollama normally runs in the background after installation. If it is not
running, open the Ollama application from the Start menu. You can also
start the service from a terminal with:

``` powershell
ollama serve
```

If you see an error saying that port `11434` is already in use, Ollama
is probably already running. Do not start a second server; try the next
step.

### macOS

Download and install Ollama from https://ollama.com/download, then open
the Ollama application.

Alternatively, the official command-line installation method is:

``` bash
curl -fsSL https://ollama.com/install.sh | sh
```

### Linux

Open a terminal and run the official installation command:

``` bash
curl -fsSL https://ollama.com/install.sh | sh
```

For distribution-specific or manual installation details, see the
[official Linux instructions](https://docs.ollama.com/linux).

## 2. Download and run Llama 3.1

Open Command Prompt or PowerShell on Windows, or Terminal on
macOS/Linux.

Run:

``` bash
ollama pull llama3.1
```

Wait for the model download to finish. The default `llama3.1` model is
the 8B variant and requires several gigabytes of disk space.

To check that the model works, run:

``` bash
ollama run llama3.1
```

Type a simple question, for example:

``` text
Write a Python function that adds two numbers.
```

To leave the model chat, type `/bye`.

You can also check downloaded models with:

``` bash
ollama list
```

## 3. Get the project

Clone the repository:

``` bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

Enter the project folder:

``` bash
cd YOUR-REPOSITORY
```

Replace the example GitHub URL and folder name with the actual
repository details.

If you downloaded the repository as a ZIP file, extract it and open a
terminal in the extracted folder.

## 4. Create a Python virtual environment (recommended)

A virtual environment keeps this project's Python packages separate from
other projects.

### Windows

``` powershell
python -m venv .venv
.venv\Scripts\activate
```

If PowerShell blocks activation, use Command Prompt and run:

``` bat
.venv\Scripts\activate.bat
```

### macOS / Linux

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

## 5. Install Python dependencies

First, update pip:

``` bash
python -m pip install --upgrade pip
```

Install the required packages:

``` bash
python -m pip install -r requirements.txt
```

The current example requires:

``` bash
python -m pip install streamlit ollama
```

**Important:** The package name is `streamlit`, not `streamlist`.

## 6. Run the Streamlit application

Make sure Ollama is running and that `llama3.1` has been downloaded.

From the repository root, run the script:

``` bash
streamlit run streamlitollama.py
```

If your example is stored in a subfolder, use its actual path, for
example:

``` bash
streamlit run projects/02-python-code-generator/app.py
```

Streamlit will print a local URL in the terminal, usually:

``` text
http://localhost:8501
```

Open that address in your web browser.

To stop the application, return to the terminal and press `Ctrl+C`.

## 7. Troubleshooting

### `ollama` is not recognized

-   Confirm that Ollama is installed.
-   Close and reopen your terminal so it can refresh the PATH.
-   Run `ollama --version` again.
-   If it still fails, reinstall Ollama using the official installer.

### Connection refused at `127.0.0.1:11434`

The Ollama service may not be running.

-   Open the Ollama desktop application.
-   Or run `ollama serve` in a terminal if the service is not already
    running.
-   Do not launch a second server if the port is already occupied.

### Port `11434` is already in use

This commonly means Ollama is already running in the background. You
generally do not need to run `ollama serve` again. Try:

``` bash
ollama list
```

### `streamlit` is not recognized

Install the dependencies using the same Python interpreter that will run
the app:

``` bash
python -m pip install streamlit ollama
```

Then launch Streamlit this way:

``` bash
python -m streamlit run streamlitollama.py
```

Using `python -m streamlit` can help when the `streamlit` command is not
on your PATH.

### `No module named ollama`

Activate your virtual environment and run:

``` bash
python -m pip install ollama
```

### The model cannot be found

Download it:

``` bash
ollama pull llama3.1
```

Confirm the exact model name:

``` bash
ollama list
```

## Security notice

The initial code-generator example executes Python code returned by an
AI model using `exec()`. Executing generated code can modify files,
access data, run system commands, or cause other unintended effects.

**Only experiment with code you understand and trust. Do not expose this
prototype to untrusted users or deploy it as a public service in its
current form.** A production-ready version should run generated code
inside a properly isolated sandbox with strict resource, filesystem,
network, and time limits. Prompt instructions alone are not a security
boundary.

## Known prototype limitations

The first uploaded example is an early learning prototype, not yet a
production-ready application. Before presenting it as a stable release,
maintainers should review at least the following:

-   Add robust handling for Ollama connection errors and
    model-not-installed errors.
-   Add a maximum retry count instead of an unbounded
    generation-and-execution loop.
-   Restore `sys.stdout` safely even if execution raises an exception.
-   Initialize and validate Streamlit session state before displaying a
    code explanation.
-   Review the Q&A output variable: the current script stores the
    explanation in `answer` but displays `response`.
-   Replace direct execution of model-generated code with an isolated
    sandbox before accepting untrusted input.

These are good first issues for contributors.

## Contributing

Contributions are welcome from Python beginners and experienced
developers.

1.  Fork this repository.
2.  Create a feature branch.
3.  Make a focused change.
4.  Test your changes locally.
5.  Add or update documentation when needed.
6.  Open a Pull Request and explain what you changed.

Suggested contribution areas:

-   New Streamlit interfaces for Ollama models.
-   Better prompts and model selection.
-   Chat history and streaming responses.
-   Error handling and usability improvements.
-   Python explanations and beginner-friendly comments.
-   Tests, screenshots, and documentation.
-   Safe execution and sandboxing improvements.

Please open an issue before starting a large change so the community can
discuss the idea.

## Project roadmap

-   [ ] Basic Ollama + Streamlit interface
-   [ ] Improve the Python code generator
-   [ ] Add a code explanation interface
-   [ ] Add chat history
-   [ ] Add model selection
-   [ ] Add streaming responses
-   [ ] Add beginner-friendly Python learning examples
-   [ ] Add automated tests
-   [ ] Add secure sandboxed code execution
-   [ ] Publish contribution guidelines and community standards

## License

This project is licensed under the MIT License.

You are free to use, modify, distribute, and contribute to this project under the terms of the MIT License.

See the [LICENSE](LICENSE) file for details.


## Useful links

-   [Ollama website](https://ollama.com/)
-   [Ollama downloads](https://ollama.com/download)
-   [Ollama model library](https://ollama.com/library)
-   [Ollama documentation](https://docs.ollama.com/)
-   [Streamlit documentation](https://docs.streamlit.io/)
-   [Python documentation](https://docs.python.org/3/)

------------------------------------------------------------------------

**If you find this project useful, consider starring the repository,
opening an issue, or contributing a project of your own.**


## Screenshots

### Ollama Python Code Generator

Here is a preview of the Streamlit application running locally with Ollama and Llama 3.1.

![Ollama Streamlit UI](assets/screenshots/ollama-streamlit-ui.png)


