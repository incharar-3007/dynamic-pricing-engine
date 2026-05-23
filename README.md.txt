# 💰 Dynamic Pricing Engine using Machine Learning

## 📌 Project Overview
This project is an AI-based Dynamic Pricing Engine designed for e-commerce platforms. It predicts optimal product prices based on sales and inventory levels using a machine learning model and exposes the prediction through a FastAPI backend and Streamlit frontend.

The system helps simulate real-world pricing strategies used by platforms like Amazon and Uber where prices change dynamically based on demand and supply.

---

## 🎯 Problem Statement
Static pricing strategies fail in competitive e-commerce environments. This project solves the problem by building a system that dynamically adjusts product prices using machine learning predictions based on business factors like sales and inventory.

---

## 🧠 Objective
To build an end-to-end machine learning system that:
- Predicts optimal product prices
- Provides real-time API access
- Offers a user-friendly dashboard
- Demonstrates dynamic pricing behavior

---

## 🛠️ Tech Stack
- Python
- Pandas
- NumPy
- Scikit-learn
- FastAPI
- Streamlit
- Joblib

---

## ⚙️ System Architecture

User Input (Streamlit UI)
        ↓
FastAPI Backend (/predict API)
        ↓
Machine Learning Model
        ↓
Predicted Price Output

---

## 📊 Features
- Machine learning-based price prediction
- Real-time API using FastAPI
- Interactive UI using Streamlit
- Model persistence using Joblib
- End-to-end working system

---

## 📥 Input Features
- Sales
- Inventory

---

## 📤 Output
- Recommended Product Price

### Example:
Input:
Sales = 20
Inventory = 40

Output:
Recommended Price = 124.0