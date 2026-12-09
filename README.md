# 🛒 Retail Shopping Invoice Generator

<p align="center">
  <b>A Python-Based Console Application for Generating Retail Shopping Invoices</b>
  <br><br>
  <img src="https://img.shields.io/badge/Language-Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Project-Console%20Based-green?style=for-the-badge">
</p>

<p align="center">
  Simplifying retail billing through automated invoice generation.
</p>

## Python Mini Project

| **Field** | **Details** |
|---|---|
| **Department** | Electrical Engineering |
| **Institute** | Dr. B. C. Roy Engineering College, Durgapur |
| **Laboratory** | Python Programming Laboratory |
| **Laboratory Code** | EE - 394 |
| **Lab Instructor** | Kingsuk Majumdar, Ph.D. (Engg.) |
| **STA** | Mr. Rathin Roy |

## Group Members

| **Student Name** | **University Roll Number** | **Dept.** |
|---|---|---|
| Sounak Hazra | 120016254040 | EE |
| Souri Mondal | 120016254041 | EE |
| Sourodeep Saha | 120016254042 | EE |
| Sovan Dhal | 120016254045 | EE |

## 📌 Project Description

The **Retail Shopping Invoice Generator** is a simple, console-based Python application designed to generate a shopping invoice for a retail store. It accepts customer information and details of the purchased items, calculates the total cost, applies a discount, calculates GST, and determines the final bill amount.

After completing the calculations, the program saves the invoice details in a text file named `invoice.txt`. The project demonstrates the use of Python input/output operations, loops, arithmetic calculations, string formatting, the `datetime` module, and file handling.

## 🔗 Problem Statement

Preparing shopping bills manually can be time-consuming and may lead to calculation errors, especially when a customer purchases multiple items. Calculating item amounts, applying discounts, adding GST, and preparing a final invoice separately can make the billing process less convenient.

This project provides a basic automated solution that accepts shopping details, performs the required billing calculations, and generates a text-based invoice for the customer.

## ⚙️ Algorithm

**STEP-1:** Import the date class from the datetime module and display the retail store heading.

**STEP-2:** Accept the customer's name and number of items, initialise the total amount, and create the invoice with customer details and the current date.

**STEP-3:** Use a for loop to accept each item's name, quantity, and price, calculate its amount, update the total, and add the item details to the invoice.

**STEP-4:** Accept the discount and GST percentages, calculate the discount amount, discounted subtotal, GST amount, and final bill.

**STEP-5:** Add the billing summary and thank-you message to the invoice, save it in invoice.txt, and display the success message along with the final bill amount.
## 📂 Project Directory Structure

```text
Retail-Shopping-Invoice-Generator/
├── README.md
├── Src/
|   └──main.py
├── output/
│   └── Invoice.txt
|
├── screenshots/
│   ├── Main Menu.png   
│   └── Generated Invoice.png
|
└── LICENSE
```

The `invoice.txt` file is generated in the program's current working directory when the program is executed. The screenshots and project report folders are suggested documentation folders; add them if those materials are available.

## Software Requirements and Dependencies

- Python 3.x.
- Python standard-library module: `datetime`.
- A text editor or Python IDE, such as IDLE, Visual Studio Code, or PyCharm.
- No third-party Python packages are required.

## Installation and Execution

1. Install Python 3 on your computer.
2. Download or copy the project folder to your computer.
3. Open a terminal or command prompt in the project directory.
4. Check the Python installation:

   ```bash
   python --version
   ```

5. Run the program:

   ```bash
   python main.py
   ```

   On some systems, use:

   ```bash
   python3 main.py
   ```

6. Enter the customer name, number of items, and the details requested for each item.
7. Enter the discount and GST percentages.
8. After successful execution, find the generated `invoice.txt` file in the current working directory.

No `pip install` command is required because the program uses only Python's standard library.

## Main Program Components

The supplied source code is written as a straight-line program rather than being divided into user-defined functions.

| **Component** | **Purpose** |
|---|---|
| `from datetime import date` | Imports the `date` class to obtain the current date. |
| Customer input | Accepts the customer's name and number of purchased items. |
| Invoice initialisation | Creates the initial invoice text and sets the running total to zero. |
| `for` loop | Repeats the item-entry process for the number of items entered by the user. |
| Item amount calculation | Calculates each item's amount using quantity multiplied by price. |
| Discount calculation | Calculates the discount amount and discounted subtotal. |
| GST calculation | Calculates GST on the discounted subtotal. |
| Final bill calculation | Adds GST to the discounted subtotal. |
| File handling | Writes the completed invoice to `invoice.txt`. |
| Final output | Displays a success message and the final bill amount. |

## Sample Output Screenshots

 

### 1.  Main Menu and User input data

![Main Menu](Screenshot/Main%20Menu.png)

 ### 2. Generated invoice file

![Generated Invoice](Screenshot/Generated%20Invoice.png)

This screenshot should show the contents of `invoice.txt`, including the customer details, date, purchased items, subtotal, discount, GST, final bill, and thank-you message.

## Individual Contribution of Team Members

The Invoice Generator was developed collaboratively by four team members. Each member was assigned specific responsibilities to ensure the successful completion of the project.

| **S. No.** | **Name** | **Contribution** |
|:---:|:---|:---|
| **1** | Sourodeep Saha | Responsible for preparing project documentation, explaining the program structure, writing comments, and organizing the project details. Also contributed to coding and maintaining the overall presentation of the project. |
| **2** | Sounak Hazra | Handled major programming responsibilities, including implementing GST calculations (CGST and SGST), calculating the grand total, managing product records, and ensuring accurate invoice generation. |
| **3** | Souri Mondal | Took responsibility for the most challenging programming tasks, including developing the main invoice generation logic, implementing product input and calculation processes, handling file operations using sys.stdout, and ensuring that the generated invoice is properly stored in a text file. |
| **4** | Sovan Dhal | Contributed to coding, testing, debugging, and verifying the program's output. Also assisted in preparing and organizing project documentation and ensuring the program works correctly. |
 




## Testing and Validation

The following test cases can be used to check the program's main operations. Record the actual results after running the program with each test input.

| **Sl. No.** | **Test Case** | **Expected Behaviour** |
|:---:|---|---|
| 1 | Enter a customer name and a valid number of items | The program accepts the customer details. |
| 2 | Enter details for one item | The program calculates quantity × price. |
| 3 | Enter details for multiple items | The program processes each item using the loop and adds the amounts. |
| 4 | Enter a discount percentage of 0 | No discount is deducted. |
| 5 | Enter a valid discount percentage | The discount amount is calculated and deducted from the total. |
| 6 | Enter a GST percentage of 0 | No GST is added. |
| 7 | Enter a valid GST percentage | GST is calculated on the discounted subtotal. |
| 8 | Complete the billing process | The final bill is calculated and displayed. |
| 9 | Check the invoice file after execution | `invoice.txt` is created or overwritten with the invoice details. |
| 10 | Check the invoice date | The current date is included in the invoice. |

 

## Limitations

- The application uses a command-line interface rather than a graphical user interface.
- The program does not maintain a database of customers or previous invoices.
- The invoice is saved as a plain text file.
- The program uses write mode (`"w"`), so a new run overwrites the previous `invoice.txt` file.
- Input validation is limited.
- The program does not include a facility to search, edit, or retrieve previously generated invoices.
- The program does not automatically print the invoice.

## Future Scope

- Develop a graphical user interface for easier operation.
- Add stronger validation for customer and item inputs.
- Store multiple invoices using unique invoice numbers.
- Add customer contact details and payment information.
- Generate invoices in PDF format.
- Add options to view, search, and retrieve previous invoices.
- Add a facility to print invoices directly.

## References

- Python Software Foundation. `datetime` — Basic date and time types. Python 3 Documentation. Available at: https://docs.python.org/3/library/datetime.html
- Python Software Foundation. `Built-in Functions` — `input()` and `print()`. Python 3 Documentation. Available at: https://docs.python.org/3/library/functions.html
- Python Software Foundation. `Reading and Writing Files`. Python 3 Documentation. Available at: https://docs.python.org/3/tutorial/inputoutput.html

## ACKNOWLEDGEMENT

We would like to express our sincere gratitude to our Lab Instructor, **Dr. Kingsuk Majumdar, Ph.D. (Engg.)**, and STA, **Mr. Rathin Roy**, along with the Department of Electrical Engineering, **Dr. B. C. Roy Engineering College, Durgapur**, for providing the opportunity to complete this Python Mini Project.

 
## Conclusion

The Retail Shopping Invoice Generator demonstrates how Python can be used to automate a basic retail billing process. It combines user input, loops, arithmetic operations, date handling, string operations, and file handling to prepare and save a shopping invoice.

 

 
