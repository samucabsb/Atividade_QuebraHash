# 9-Digit Password Hash Cracker

## 📌 Overview
This repository contains a concurrency and distributed systems laboratory focused on cybersecurity concepts. The objective was to implement a brute-force algorithm to crack a 9-digit hashed password by leveraging parallel processing to minimize decryption time.

## 🧠 Development Approach
* **Concurrency Pattern:** The workload (number space from 000,000,000 to 999,999,999) was divided into chunks and distributed across multiple worker threads/processes.
* **Performance Optimization:** Analyzed the trade-off between thread overhead and processing speed to find the optimal number of workers based on CPU core availability.

## 🚀 Key Features
* Distributed workload generation for hash matching.
* Cryptographic hash comparison logic.
* Execution time monitoring and benchmarking for serial vs. parallel approaches.

## 🛠️ Tech Stack
* Python
* Hashlib (Cryptography)
* Multiprocessing / Threading Libraries
