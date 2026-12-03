# 🏧 ATM Machine Simulator (Python)

A command-line ATM simulator written in Python. It checks a PIN with limited attempts, validates withdrawal amounts, and calculates which ৳1000 and ৳500 notes to dispense. All messages are shown in **Bangla**.

> Built as a class assignment to practice `while` loops, conditionals, `//` and `%` operators, and f-strings.

---

## ✨ Features

- 🔐 **PIN check**: up to 3 attempts, with the number of remaining attempts shown after each wrong PIN
- 🔒 **Card lock**: after 3 wrong attempts the card is locked and the program stops
- 💸 **Withdrawal validation**: rejects invalid amounts and asks again
- 💵 **Note calculation**: dispenses as many ৳1000 notes as possible, then ৳500 notes
- 🧾 **Receipt**: shows the amount withdrawn, notes dispensed, and the remaining balance
- 🔁 **Multiple transactions**: after a withdrawal, the user can choose to do another one (the balance carries over)

---

## 📋 ATM Rules

| Rule                         | Value                   |
| ---------------------------- | ----------------------- |
| Starting balance             | ৳25,000                 |
| Correct PIN                  | `1234`                  |
| Maximum PIN attempts         | 3                       |
| Notes available              | ৳1000 and ৳500 only     |
| Maximum per withdrawal       | ৳20,000                 |
| Amount must be a multiple of | ৳500                    |
| Enter `0`                    | Cancels the transaction |

---

## 🚀 How to Run

**Requirements:** Python 3.6 or higher (f-strings are used).

```bash
# 1. Run the program
python3 atm_machine.py
```

---

## 🧠 How It Works

### 1. PIN verification

```
Start → Ask for PIN → Correct? ──Yes──► Welcome, go to withdrawal
                          │
                          No
                          ▼
              Attempts used < 3? ──Yes──► Show attempts left, ask again
                          │
                          No
                          ▼
                 Card locked 🔒, exit
```

### 2. Withdrawal checks (in this order)

1. Amount is `0` → transaction cancelled
2. Amount is negative → invalid amount
3. Amount is above ৳20,000 → maximum limit message
4. Amount is above the balance → insufficient balance
5. Amount is not a multiple of ৳500 → ask for a valid amount
6. Otherwise → dispense notes and update the balance

### 3. Note calculation

```python
num_1000_notes = amount // 1000
num_500_notes = (amount % 1000) // 500
```

**Example:** `7500`

- `7500 // 1000` = **7** notes of ৳1000
- `7500 % 1000` = 500, and `500 // 500` = **1** note of ৳500

---

## 🧪 Test Cases

| Input                                   | Expected result                                |
| --------------------------------------- | ---------------------------------------------- |
| PIN `1111`, `2222`, `3333`              | Card gets locked, program ends                 |
| PIN `0000`, then `1234`                 | Access granted on the 2nd attempt              |
| Withdraw `7500`                         | ৳1000 × 7, ৳500 × 1, remaining balance ৳17,500 |
| Withdraw `2300`                         | Error: enter a multiple of ৳500                |
| Withdraw `30000`                        | Error: maximum ৳20,000 per withdrawal          |
| Withdraw `1500`                         | ৳1000 × 1, ৳500 × 1                            |
| Withdraw `-500`                         | Error: invalid amount, balance unchanged       |
| Withdraw `20000`, then `y`, then `7500` | Error: insufficient balance (only ৳5,000 left) |

---

## 🖥️ Sample Run

```
আপনার PIN দিন: 0000
ভুল PIN। আর 2 বার সুযোগ আছে।
আপনার PIN দিন: 1234
ATM-এ স্বাগতম!
কত টাকা তুলবেন? (বাতিল করতে 0 দিন): 7500
লেনদেন সফল হয়েছে! আপনি ৳7500 তুলেছেন।
নোট: ৳1000 × 7টা, ৳500 × 1টা।
বাকি ব্যালান্স: ৳17500।
আরেকটা লেনদেন করবেন? (y/n): n
ATM ব্যবহার করার জন্য ধন্যবাদ। বিদায়!
```

---

## 📚 Concepts Practiced

- `while` loops and nested loops
- `if / elif / else` chains and the order of checks
- `//` (floor division) and `%` (modulo)
- Using a flag variable (`authenticated`)
- f-strings for formatted output
- `break` for exiting loops

---

## 👤 Author

**Redwan**
Frontend developer based in Dhaka, Bangladesh
