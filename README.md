# Binance Futures Testnet Trading Bot

## Overview

This project is a simple Python trading bot for Binance Futures Testnet (USDT-M).

It supports:

* MARKET orders
* LIMIT orders
* BUY and SELL sides
* CLI input using argparse
* Logging and error handling

---

## Setup

### 1. Clone repository

```bash
git clone <your-github-link>
cd trading_bot
```

### 2. Create virtual environment

```bash
py -3.10 -m venv venv
```

Activate virtual environment:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

---

## Run Examples

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --qty 0.001 --price 50000
```

---

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│
├── logs/
├── cli.py
├── requirements.txt
├── README.md
```

---

## Assumptions

* Binance Futures Testnet account is already created
* API keys are stored in `.env`
* Testnet URL is used for all futures orders
