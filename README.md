# 🧠 Data Science Intelligence Platform

**An Enterprise-Grade, AI-Powered Analytics & Machine Learning Suite.**

This platform unifies the entire data science workflow—from ingestion to production deployment—into a single, intelligent interface. Capable of understanding complex datasets, cleaning messy data, training models, and explaining results in plain English, it acts as a virtual Principal Data Scientist.

---

## 🚀 Key Features

### 🔹 1. Intelligent Data Ingestion
*   **Universal Support:** Drag-and-drop support for CSV, Excel, JSON, and Parquet files.
*   **Smart Detection:** Automatically infers schema, detects encoding issues, and summarizes dataset structure.

### 🔹 2. Automated EDA (Exploratory Data Analysis)
*   **Dynamic Visualization:** The AI automatically selects the best charts (Scatter, Bar, Box, Heatmap) based on data content.
*   **Insight Generation:** Provides natural language summaries of trends, correlations, and anomalies.
*   **Zero-Code:** No plotting code required; just ask questions or let the system auto-analyze.

### 🔹 3. Autonomous Data Cleaning
*   **Self-Healing Data:** Automatically detects and suggests fixes for missing values, duplicates, and inconsistent formatting.
*   **Smart Type Conversion:** Intelligently corrects data types (e.g., converting "1,000" string to integer).
*   **Audit Trail:** Keeps a full history of all cleaning operations.

### 🔹 4. Feature Engineering & AutoML
*   **Feature Creation:** AI suggests new features (e.g., extracting "Month" from "Date" or "Interaction Terms") to boost model performance.
*   **One-Click Training:** Automatically trains multiple models (Random Forest, XGBoost, Linear Regression) to find the best fit.
*   **Performance Metrics:** Displays comprehensive evaluation metrics (Accuracy, F1-Score, RMSE) in real-time.

### 🔹 5. Explainable AI (XAI)
*   **"Why did it predict that?"**: Deconstructs model decisions into human-readable explanations.
*   **Feature Importance:** Visually highlights which variables drove specific outcomes.
*   **Transparency:** Ensures black-box models are no longer a mystery.

### 🔹 6. Semantic Memory & Customization
*   **Long-Term Memory:** Remembers your past projects, preferences, and coding style.
*   **Vector Search:** Semantically searches through millions of past interactions to find relevant insights.
*   **Personalized Experience:** Adapts its tone and technical depth based on your expertise level.

### 🔹 7. Enterprise Security
*   **Role-Based Access Control (RBAC):** Granular permissions for Admins and Users.
*   **Secure Authentication:** Hashed password storage and session management.
*   **Audit Logging:** Tracks every user action and AI query for compliance.

---

## 🛠️ Technology Stack

*   **Frontend:** Streamlit (Python-based Reactive UI)
*   **Backend:** Python 3.10+
*   **Database:** PostgreSQL (with `pgvector` extension for AI Memory)
*   **AI Engine:** State-of-the-Art Large Language Models (LLMs) via API
*   **Data Processing:** Pandas, NumPy, Scikit-learn
*   **Visualization:** Plotly, Matplotlib

---

## 📦 Installation & Setup

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/harishgg20/Data-Science-Intelligence-Platform.git
    cd Data-Science-Intelligence-Platform
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Environment**
    Create a `.env` file in the root directory:
    ```env
    DATABASE_URL=postgresql://user:password@localhost:5432/datasci_db
    AI_API_KEY=your_api_key_here
    ```

4.  **Run the Application**
    ```bash
    streamlit run app.py
    ```

---

## 🛡️ License

Private & Confidential. All rights reserved.
