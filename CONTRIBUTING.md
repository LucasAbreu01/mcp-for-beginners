# Contributing to MCP for Beginners

Thank you for your interest in contributing to the Model Context Protocol (MCP) for Beginners curriculum! We welcome contributions from the community to help improve this resource.

## Getting Started

1.  **Fork the repository**: Click the "Fork" button on the top right of the repository page.
2.  **Clone your fork**: `git clone https://github.com/YOUR_USERNAME/mcp-for-beginners.git`
3.  **Create a branch**: `git checkout -b my-new-feature`

## Navigating the Code

The repository is organized into modules (e.g., `01-CoreConcepts`, `03-GettingStarted`). Each module contains documentation and code samples.

### Python Samples

We have standardized the Python samples to include a `requirements.txt` file where applicable. To run a Python sample:

1.  Navigate to the sample directory (e.g., `cd 03-GettingStarted/samples/python`).
2.  Create a virtual environment (optional but recommended):
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4.  Run the sample code as instructed in the module's README.

## Submitting Changes

1.  **Make your changes**: Edit the code or documentation.
2.  **Test your changes**: Ensure that the code runs correctly and that you haven't introduced any errors.
3.  **Commit your changes**: `git commit -am 'Add some feature'`
4.  **Push to the branch**: `git push origin my-new-feature`
5.  **Create a Pull Request**: Go to the original repository and click "New Pull Request".

## Code of Conduct

Please note that this project is released with a [Code of Conduct](./CODE_OF_CONDUCT.md). By participating in this project you agree to abide by its terms.

Thank you for contributing!
