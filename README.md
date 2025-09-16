📖 Frameworks Assignment – CORD-19 Metadata Explorer

This project explores the CORD-19 dataset (metadata.csv), which contains metadata on COVID-19 research papers.

The workflow includes:

Data Loading & Cleaning (Colab notebook)

Exploratory Data Analysis (EDA) (publication trends, journals, word frequencies)

Streamlit App for interactive exploration

📂 Repository Structure
Frameworks_Assignment/
│
├── notebook.ipynb          # Colab notebook with data cleaning & analysis
├── metadata_cleaned.csv    # Cleaned dataset (sampled & processed for app)
├── app.py                  # Streamlit web app
├── requirements.txt        # Dependencies list
└── README.md               # Project documentation

⚙️ Requirements

Python 3.7+

Install dependencies with:

pip install -r requirements.txt

🚀 Running the Streamlit App

Clone this repo:

git clone https://github.com/your-username/Frameworks_Assignment.git
cd Frameworks_Assignment


Run the app:

streamlit run app.py


Open in your browser at: http://localhost:8501

📊 Features in the App

Preview sample of the dataset

Interactive filters (by year, journal)

Publications over time (line chart)

Top publishing journals (bar chart)

Word cloud of paper titles

Distribution of sources
