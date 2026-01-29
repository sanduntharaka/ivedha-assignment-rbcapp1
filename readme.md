# Setup Instructions

## 1. Create a Virtual Environment

For Windows, WSL, or Linux:

```sh
python -m venv venv
```

## 2. Activate the Virtual Environment

- **Windows:**
  ```sh
  venv\Scripts\activate
  ```
- **WSL/Linux:**
  ```sh
  source venv/bin/activate
  ```

## 3. Install Dependencies

```sh
pip install -r requirements.txt
```

## 4. Create Log Directory (Linux/WSL)

```sh
sudo mkdir -p /var/log/services_monitor
```

## 5. Run the Application : Test 1

```sh
python3 src/services_monitor.py
```
