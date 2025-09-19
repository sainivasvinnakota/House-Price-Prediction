# House Price Prediction

A simple machine learning project that predicts house prices based on area, number of bedrooms, and bathrooms.  
Built using **Python**, **Flask**, and **Scikit-Learn**.

---

## 🚀 Features
- Predicts house price using **Linear Regression**.
- Clean and simple **web interface** built with Flask.
- Generates and saves a trained model (`house_price_model.pkl`).
- Outputs comparison CSV and plots for analysis.

---

## 🛠️ Tech Stack
- Python
- Flask
- Pandas
- NumPy
- Scikit-Learn
- Matplotlib
- Seaborn

---

## 📂 Project Structure
house_price_project_final/
│
├── data/
│ └── house_prices.csv # Dataset
│
├── outputs/
│ ├── house_price_model.pkl # Saved model
│ └── comparison.csv # Predictions vs Actual values
│
├── app.py # Flask web app
├── train.py # Script to train the model
├── predict.py # CLI prediction script
├── requirements.txt # Dependencies
└── README.md # Project documentation


---

## ⚙️ How to Run Locally

### **1. Create a virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate

2. Install dependencies
pip install -r requirements.txt

3. Train the model
python train.py

4. Run the web app
python app.py


Then open your browser and go to:

http://127.0.0.1:5000

📊 Sample Prediction

Example inputs:

Area = 1500 sq.ft

Bedrooms = 3

Bathrooms = 2

Predicted Output:

Predicted Price: 487,217.68

🤝 Contributing

Feel free to fork this repo and submit pull requests to improve the project.

📝 License

This project is open-source and free to use.


---

## **Step 3. Save and Exit Nano**
1. Press **CTRL + O** → Hit **Enter** to save.  
2. Press **CTRL + X** to exit Nano.

---

## **Step 4. Add and Commit the README**
Now in your terminal, run:

```bash
git add README.md
git commit -m "Added project README file"

Step 5. Push to GitHub

If you haven't connected your repo yet, do this:

git remote add origin <your-github-repo-url>
git branch -M main
git push -u origin main


Example:

git remote add origin https://github.com/sainivasvinnakota/house_price_project_final.git
git branch -M main
git push -u origin main