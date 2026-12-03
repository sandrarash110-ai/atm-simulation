# Python Console ATM Simulation

A beginner-friendly console-based ATM simulation in Python featuring PIN authentication, balance inquiry, deposits with input validation and limits, withdrawals, and session re-login.

## Features
- Multi-user PIN authentication using a dictionary and parallel lists
- Check account balance
- Deposit money with `ValueError` handling, positive-amount validation, and a deposit limit check
- Withdraw money with `ValueError` handling, positive-amount validation, and insufficient-balance check
- Loop back to the PIN prompt after exiting a session

## Demo Accounts (For Testing Only)
- **Alex** — PIN: `1234`
- **Bob** — PIN: `4567`
- **Rose** — PIN: `8910`

## How to Run
```bash
python atm.py