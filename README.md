# 📊 Automated API Data Pipeline using Python

## 🚀 Project Overview

This project demonstrates how to build a simple automated data pipeline using Python.

The script fetches real-time data from an API, processes the JSON response, converts it into a structured Pandas DataFrame, and stores the cleaned data as a CSV file.

Additionally, the process is automated using Windows Task Scheduler, making it run without manual intervention.

This simulates a real-world data engineering workflow.

## 🎯 Problem Statement

Raw API data is often unstructured and difficult to analyze directly.
The goal of this project is to:

Extract data from an API

Transform it into a structured format

Store it for analysis

Automate the process

## 🛠️ Tech Stack

Python

Pandas

Requests

JSON

Windows Task Scheduler

## ⚙️ Workflow Architecture

1️⃣ Send request to API endpoint
2️⃣ Receive JSON response
3️⃣ Parse and extract relevant fields
4️⃣ Convert to Pandas DataFrame
5️⃣ Clean & structure the data
6️⃣ Save output as CSV
7️⃣ Automate execution using Task Scheduler

📂 Project Structure
📁 API-Data-Pipeline
 ├── main.py
 ├── output.csv
 ├── requirements.txt
 └── README.md

## 💻 How to Run the Project

Step 1: Clone the Repository
git clone <your-github-link>
cd API-Data-Pipeline

Step 2: Install Dependencies
pip install -r requirements.txt

If requirements.txt is not available:
pip install pandas requests

Step 3: Run the Script
python main.py

## ⏰ Automation (Windows Task Scheduler)

The script is scheduled using Task Scheduler to run automatically at a defined time.

### Steps followed:

Created a Basic Task

Selected trigger time

Added Python executable path

Passed script file as argument

Configured working directory

This enables automated data collection without manual execution.

## 📊 Sample Output

The script generates a structured CSV file containing cleaned API data ready for analysis.

(Add screenshot here)

## 📚 Key Learnings

Working with REST APIs

Handling nested JSON data

Data transformation using Pandas

Automating scripts using Task Scheduler

Understanding basic data pipeline concepts

## 🔮 Future Improvements

Add logging system

Implement error handling & retry mechanism

Store data in SQL database

Deploy on cloud (AWS / Azure)

Add dashboard visualization

I’m building hands-on projects to transition deeper into the Data Analytics & Data Engineering domain.

More projects coming soon 🚀
