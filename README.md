# Active Defense Framework for Breach-Time Data Protection

## About the Project

The Active Defense Framework is a Python-based cybersecurity project designed to protect sensitive data during suspected security breaches.

It detects suspicious activities using risk-based monitoring and activates defense mechanisms to protect real data, deceive attackers and slow down unauthorized access.

## Features

- **AES-256-GCM Encryption:** Protects sensitive information.
- **Risk-Based Detection:** Identifies suspicious user activity.
- **Cyber Deception:** Uses realistic fake data to mislead attackers.
- **Honeypot Concept:** Provides decoy resources to observe suspicious interactions.
- **Data Tarpitting:** Delays responses to waste attacker time.
- **Security Logging:** Records activities for forensic analysis.
- **Flask Dashboard:** Provides a web-based interface.

## Technologies Used

- Python
- Flask
- AES-256-GCM
- Cryptography Library
- Faker
- Watchdog / Monitoring Concepts
- SQLite / JSON-based Storage

## Project Files

| File | Purpose |
|---|---|
| a.py | Main application |
| crypto.py | Encryption and decryption |
| d.py | Decoy data and tarpit |
| log.py | Security event logging |
| setuser.py | Demo user setup |
| attack_simulator.py | Attack simulation |
| normal_user.py | Normal user simulation |

## Installation

Clone the repository:

```bash
git clone https://github.com/BhxvyaMangal/active-defense-framework.git](https://github.com/BhxvyaMangal/active-defense-framework.git
```

Move into the project directory:

```bash
cd active-defense-framework
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Project

Set up demo users:

```bash
python setuser.py
```

Start the Flask application:

```bash
python a.py
```

Run the normal user simulation:

```bash
python normal_user.py
```

Run the attack simulation:

```bash
python attack_simulator.py
```

## Disclaimer

This project is developed for educational and cybersecurity research purposes. Use it only in authorized testing environments.

---

**Project:** Active Defense Framework for Breach-Time Data Protection

SCREENSHOTS:   <img width="1600" height="729" alt="ss1" src="https://github.com/user-attachments/assets/1f7c15ca-5897-4e11-8edf-d7e55bfb7d7f" />
<img width="1600" height="873" alt="ss2" src="https://github.com/user-attachments/assets/b9ce628b-5a95-4cbb-9a2d-b5b039e69400" />



