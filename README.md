# Retail QA Tool 👕

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![LangChain](https://img.shields.io/badge/LangChain-Enabled-green)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![Google Gemini](https://img.shields.io/badge/AI-Google%20Gemini-orange)

An intelligent, AI-powered question-answering application allowing users to query a T-Shirt inventory database using natural language. Built with **LangChain**, **Google Gemini Pro**, and **Streamlit**.

## 📋 Overview

The **Retail QA Tool** bridges the gap between non-technical users and SQL databases. Instead of writing complex SQL queries, users can ask questions like *"How many white Nike t-shirts do we have?"* or *"What is the total revenue if we sell all XL shirts?"*. The system translates these questions into accurate SQL queries, executes them against the database, and presents the answer in a user-friendly format.

### Key Features
*   **Natural Language to SQL**: Automatically converts English questions into MySQL queries.
*   **Few-Shot Learning**: Uses a set of predefined examples to "teach" the model how to handle specific domain queries accurately.
*   **Vector Similarity Search**: Leverages **ChromaDB** and **HuggingFace Embeddings** to find the most relevant examples for the current question.
*   **Interactive UI**: A modern, vibrant web interface built with **Streamlit**.
*   **Google Gemini Integration**: Utilizes Google's powerful Gemini Pro model for reasoning and generation.

## 🏗️ Architecture

1.  **User Input**: User asks a question in the Streamlit UI.
2.  **Similarity Search**: The system converts the question into a vector and finds similar "known" examples from `few_shots.py` using ChromaDB.
3.  **Prompt Construction**: A dynamic prompt is built containing the user's question, the table schema, and the selected few-shot examples.
4.  **LLM Processing**: Google Gemini Pro generates the correct SQL query based on the prompt.
5.  **Execution**: The SQL query is executed against the MySQL database.
6.  **Response**: The result is passed back to the LLM to generate a natural language answer (or displayed directly).

## 🛠️ Tech Stack

*   **Language**: Python 3.10+
*   **Frameworks**: [LangChain](https://www.langchain.com/), [Streamlit](https://streamlit.io/)
*   **LLM**: [Google Gemini Pro](https://deepmind.google/technologies/gemini/) (`gemini-1.5-flash`)
*   **Database**: MySQL
*   **Vector Store**: ChromaDB
*   **Embeddings**: HuggingFace (`sentence-transformers/all-MiniLM-L6-v2`)

## 📂 Project Structure

```bash
Retail-QA-Tool/
├── main.py               # Entry point for the Streamlit application
├── langchain_helper.py   # Core logic: Chain setup, LLM initialization, Vector store
├── few_shots.py          # Training data: Exemplar Q&A pairs for few-shot learning
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables (API Keys, DB Credentials)
├── analysis.ipynb        # Jupyter notebook for experiments and testing
└── database_setup.sql    # SQL script to initialize the database
```

## 🚀 Installation & Setup

### Prerequisites
*   Python 3.10 or higher installed.
*   MySQL Server installed and running.
*   A Google Cloud Project with the **Gemini API** enabled.

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd Retail-QA-Tool
```

### Step 2: Set Up the Database
Run the provided SQL script to create the database and tables.
You can import the file using a MySQL client (like Workbench) or command line:
```bash
mysql -u root -p < database_setup.sql
```
*This will create a database named `tshirts_company` with `t_shirts` and `discounts` tables.*

### Step 3: Install Dependencies
It is recommended to use a virtual environment.
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables
Create a `.env` file in the root directory:
```bash
touch .env
```
Add your credentials to `.env`:
```env
GOOGLE_API_KEY="your_google_ai_api_key_here"
DB_PASSWORD="your_mysql_root_password"
```

### Step 5: Run the Application
```bash
streamlit run main.py
```
The app will open in your browser at `http://localhost:8501`.

## 💡 Usage Examples

Try asking these questions in the app:
*   *"How many t-shirts do we have left for Nike in XS size and white color?"*
*   *"How much is the total price of the inventory for all S-size t-shirts?"*
*   *"If we have to sell all the Levi’s T-shirts today with discounts applied. How much revenue our store will generate?"*
*   *"How many white color Levi's shirt I have?"*

## 🤝 Contributing
Contributions are welcome!
1.  Fork the repository.
2.  Create a feature branch (`git checkout -b feature/NewFeature`).
3.  Commit your changes.
4.  Push to the branch and open a Pull Request.

## 📄 License
This project is licensed under the MIT License.