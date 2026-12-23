# 🎄 NORTHSTAR — Christmas Command Center

A festive Christmas management dashboard built with **Python** and **Streamlit**.
https://northstar-christmas-command-center-cpvwtqjbgqsd32pdkp7d9k.streamlit.app/

NORTHSTAR brings Christmas planning into one place, helping users organize gifts, manage Secret Santa assignments, track deliveries, maintain wishlists, and enjoy Christmas trivia.

## ✨ Features

### 🏠 Dashboard
- Live Christmas countdown.
- Real-time clock and greeting.
- Christmas statistics.
- Quick navigation to all sections.

### 🎁 Workshop
- Add and manage gifts.
- Track gift prices and recipients.
- Mark gifts as purchased.
- Monitor Christmas spending and budget.

### 🎅 Secret Santa
- Register participants.
- Randomly generate Secret Santa assignments.
- Prevent participants from receiving themselves.
- Privately reveal assignments.
- Reset assignments when needed.

### 🚚 Deliveries
- Register gift deliveries.
- Store tracking information.
- Update delivery statuses.
- Monitor completed and pending deliveries.

### 📝 Wishlist
- Add Christmas wishes.
- Set estimated prices and priorities.
- Track estimated wishlist spending.

### 🎄 Christmas Trivia
- Five Christmas-themed questions.
- Automatic score calculation.
- Correct-answer review.
- Play Again option.

## 🛠️ Technologies Used

- Python
- Streamlit
- JSON
- HTML and CSS

## 📦 Installation

1. Install Python.
2. Open a terminal in the project folder.
3. Install Streamlit:

   ```bash
   pip install streamlit
   ```

## ▶️ Run the Application

Execute:

```bash
streamlit run app.py
```

The application will open in your default web browser.

## 💾 Data Storage

NORTHSTAR uses JSON files to store application data locally.

- `gifts.json` — Gift registry
- `participants.json` — Secret Santa participants
- `assignments.json` — Secret Santa assignments
- `deliveries.json` — Delivery records
- `wishlist.json` — Christmas wishlist

Data is retained between application restarts.

## 📁 Project Structure

```text
NORTHSTAR/
│
├── app.py
├── README.md
├── gifts.json
├── participants.json
├── assignments.json
├── deliveries.json
└── wishlist.json
```

*JSON files are created automatically when the application saves data.*

## 🎄 Project Information

**Project Name:** NORTHSTAR — Christmas Command Center  
**Version:** 1.0.0  
**Language:** Python  
**Framework:** Streamlit

---

*Made with Python ❤️ and Christmas spirit! 🎅*
