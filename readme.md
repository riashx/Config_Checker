# Config Checker

## Overview

The Config Checker is a tool designed to validate and verify configuration files against predefined schemas and rules. It ensures that configuration files are correctly structured and contain valid values.

## Features

- Schema validation: Checks if the configuration file adheres to the specified schema.
- Rule-based validation: Allows for custom validation rules to be defined and applied.
- Error reporting: Provides detailed error messages and suggestions for fixing issues.

## Usage

1. Clone the repository:

   ```bash
   git clone https://github.com/yourusername/config-checker.git
   cd config-checker
   ```

2. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the Config Checker:

   ```bash
   python src/main.py path/to/config.json
   ```

## Configuration

The Config Checker uses JSON Schema to define the structure and constraints of the configuration files. You can customize the schema by modifying the `schema.json` file in the `src` directory.

## Validation Rules

Validation rules can be defined in the `rules.py` file. You can create custom rules by implementing the `validate` function and adding it to the `RULES` list.

## Development

You can contribute to the development of the Config Checker by following these steps:

1. Fork the repository.
2. Create a new branch for your feature or bug fix.
3. Make your changes and commit them.
4. Submit a pull request.

## License

This project is licensed under the MIT License. See the LICENSE file for more information.