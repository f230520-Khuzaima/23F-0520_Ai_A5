# 🧩 CSP-Based Sudoku Solver

## 📌 Overview
This project implements a Constraint Satisfaction Problem (CSP) based Sudoku solver in Python.  
It solves standard 9x9 Sudoku puzzles using:

- Backtracking Search  
- Forward Checking  
- AC-3 (Arc Consistency Algorithm)

The solver reads puzzles from text files and outputs the solved Sudoku grid along with performance statistics (backtrack calls and failures).

---

## ⚙️ Algorithms Used

### 1. Backtracking Search
A recursive CSP search method that assigns values to cells and backtracks when constraints are violated.

### 2. Forward Checking
After assigning a value to a cell, invalid values are removed from neighboring cells’ domains to reduce future conflicts.

### 3. AC-3 Algorithm
Ensures arc consistency by pruning inconsistent values between connected variables (row, column, and 3x3 box constraints).

---

## 📂 Input Format
Each Sudoku file must contain:
- Exactly 9 lines
- Each line contains exactly 9 digits (0–9)
- `0` represents an empty cell

### Example:
004030050
609400000
005100489
000060930
300807002
026040000
453009600
000004705
090050200

---

## 🚀 How to Run

1. Place all files in the same directory:
   - sudoku_solver.py
   - easy.txt
   - medium.txt
   - hard.txt
   - expert.txt

2. Run the program:
```bash
python sudoku_solver.py
```

---

## 📊 Output
For each puzzle, the program displays:
- Solved Sudoku grid
- Number of BACKTRACK function calls
- Number of failures

---

## 📁 Project Structure
Sudoku-CSP-Solver/
│── sudoku_solver.py
│── easy.txt
│── medium.txt
│── hard.txt
│── expert.txt
│── README.md

---

## 👨‍🎓 Author
Name: Khuzaima Aslam  
Roll No: 23F-0520  
Course: Data Structures / AI (CSP Assignment)

---

## 📌 Note
This project demonstrates CSP techniques applied to solve Sudoku efficiently using constraint propagation and search.
