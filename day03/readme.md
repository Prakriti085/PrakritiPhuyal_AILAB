# Lab 03: Introduction to Pandas, Python Modules, and API Requests

## 1. Objectives

- To understand the fundamentals of the Pandas library and its use in data manipulation.
- To learn how to create and manipulate DataFrames and perform basic statistical operations.
- To understand and implement built-in Python modules such as Math and Random.
- To learn how to send HTTP requests and retrieve JSON data from web APIs using the Requests library.

## 2. Theory

### 2.1 Pandas Library

Pandas is a popular open-source Python library used for data manipulation and analysis. It provides flexible data structures that make it easier to organize, process, and analyze structured data.

One of the main data structures in Pandas is the **DataFrame**. A DataFrame is a two-dimensional tabular data structure consisting of rows and columns, similar to a spreadsheet or database table.

Some commonly used Pandas functions and operations include:

- `pd.DataFrame()`: Creates a DataFrame from data.
- `df["column"]`: Accesses a particular column.
- `mean()`: Calculates the average of numerical values.
- `max()`: Returns the maximum value in a column.
- `sum()`: Calculates the sum of values in a column.

Pandas also supports conditional operations that allow data to be filtered and classified based on specific conditions.

### 2.2 Python Modules

A module is a file containing Python code, such as functions, variables, and classes, that can be imported and reused in another Python program.

Python provides several built-in modules that simplify programming by providing ready-to-use functionality.

**a. Math Module**

The Math module provides mathematical functions and constants for performing different mathematical operations.

Some commonly used functions and constants are:

- `math.sqrt()`: Calculates the square root of a number.
- `math.pi`: Provides the mathematical value of pi.
- `math.ceil()`: Rounds a number up to the nearest integer.

**b. Random Module**

The Random module is used to generate random numbers and select random elements from a sequence.

Some commonly used functions are:

- `random.randint(a, b)`: Generates a random integer between the specified values, including both endpoints.
- `random.choice()`: Selects a random element from a sequence.

These functions are useful in simulations, games, and other applications requiring random selection.

### 2.3 API Requests Using the Requests Library

An API (Application Programming Interface) allows different software applications to communicate and exchange data with each other.

Python provides the Requests library, which makes it easier to send HTTP requests and receive responses from web servers.

The `requests.get()` function is used to send a GET request to a specified URL and retrieve information from it.

Some important concepts include:

- **HTTP GET Request:** Used to retrieve data from a server.
- **Status Code:** Indicates the result of an HTTP request. For example, status code 200 indicates a successful request.
- **JSON (JavaScript Object Notation):** A lightweight data format commonly used for exchanging information between applications.
- **response.json():** Converts a JSON response into a Python dictionary or other corresponding Python data structures.

These concepts allow Python programs to communicate with external services and retrieve information from web APIs.

## 3. Programs Implemented

The following programs were implemented as part of this lab:

| S.N. | Program | Description |
|---|---|---|
| 1 | Pandas DataFrame and Mean | Creates a DataFrame containing names and ages and calculates the average age. |
| 2 | Student Score Analysis | Creates a DataFrame of student scores, identifies the highest score, checks pass status, and counts the number of students who passed. |
| 3 | Math and Random Modules | Demonstrates mathematical operations and random number generation using Python modules. |
| 4 | Dice Roll Simulation | Simulates two six-sided dice rolls, calculates their sum, and finds the square root of the total. |
| 5 | API Request Using Requests | Sends a GET request to the GitHub API, retrieves the response status code, and accesses JSON data. |

## 4. Discussion

In this lab, different Python libraries and modules were explored and implemented through practical programs.

The first two programs demonstrated the use of the Pandas library for creating and manipulating DataFrames. Basic statistical operations such as calculating the mean and maximum values were performed. Conditional operations were also used to determine whether students had passed and to count the number of passing students.

The third program introduced the Math and Random modules. Various mathematical functions and constants were used, while random number generation and random selection were demonstrated.

The fourth program combined both modules to simulate the rolling of two six-sided dice. The sum of the dice rolls was calculated, followed by finding its square root. This demonstrated how different modules can be used together to perform a specific task.

Finally, the fifth program demonstrated communication with an external web API using the Requests library. An HTTP GET request was sent to the GitHub API, and the response status code and JSON data were retrieved and accessed.


## 5. Conclusion

Through this lab, practical knowledge of Python libraries, modules, and API communication was gained. The use of Pandas for data organization and analysis, Math and Random modules for mathematical operations and randomization, and the Requests library for retrieving data from web APIs was explored.

Overall, this lab helped develop a better understanding of how Python libraries and external APIs can be used to perform data analysis, mathematical computations, simulations, and communication with web services.

