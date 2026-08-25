# URL Validator 🔗

A clean, modern, and robust Python console application to validate URL formats and check their server reachability.

## 📸 Demo

![URL Validator Demo](3.gif)

## 📖 What is this URL Validator?

This application is a command-line tool that lets you verify web addresses (URLs). It performs two main checks:
- **Format Validation**: Checks if the URL has a valid scheme (`http` or `https`) and a valid network location.
- **Reachability Validation**: Sends a lightweight HTTP HEAD request to determine if the URL is active and accessible (returns a status code < 400).

It features a clear text-based terminal interface with instant feedback and emoji indicators (e.g., ✅ for active URLs, ❌ for invalid formats, ⚠️ for unreachable servers).

## 🎯 Key Features

1. **Format Checking**: Safely validates the structure of any given URL.
2. **Active Server Verification**: Pings the URL to ensure the server is alive and responding.
3. **Timeout Handling**: Built-in 5-second timeout for server requests to prevent hanging on unresponsive sites.
4. **User-Friendly Prompts**: Clear instructions and feedback during execution.

## 🚀 How to Run

Follow these steps to set up and run the application on your local machine:

### Prerequisites
- [Python 3.x](https://www.python.org/downloads/) must be installed on your system.
- The `requests` module must be installed. You can install it using pip:
  ```bash
  pip install requests
  ```

### Steps
1. **Clone the repository** (or download the source code):
   ```bash
   git clone https://github.com/Kaaner4x/url-validator.git
   ```
2. **Navigate to the project directory**:
   ```bash
   cd url-validator
   ```
3. **Run the application**:
   ```bash
   python main.py
   ```
4. **Usage**:
   - The program will prompt you to enter a URL. Enter the address you want to verify:
     ```plaintext
     Please enter the URL you want to check: https://www.google.com
     ✔ URL format is valid. Checking server reachability...
     ✅ URL is active and reachable!
     ```

## 📄 License

This project is licensed under the [MIT License](LICENSE.txt). See the `LICENSE.txt` file for details.
