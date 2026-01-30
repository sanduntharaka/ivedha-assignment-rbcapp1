# Setup Instructions

## 1. Create and Activate a Virtual Environment

For **Windows**, **WSL**, or **Linux**:

```sh
python -m venv venv
```

- **Windows:**
  ```sh
  venv\Scripts\activate
  ```
- **WSL/Linux:**
  ```sh
  source venv/bin/activate
  ```

## 2. Install Dependencies

```sh
pip install -r requirements.txt
```

## 3. Run the Application

```sh
python3 services_monitor.py
```

- Logs are saved to the `out/logs` folder.

## 4. Run Docker Compose

Run Docker to execute `docker-compose` as needed.

```sh
docker-compose up -d
```

- This will start all services defined in your `docker-compose.yml` file.
- Use `docker-compose down` to stop and remove the containers.

---

# API Documentation

### 1. Check Health of All Applications

**GET** `http://127.0.0.1:8000/healthcheck`

**Sample Response:**

```json
{
  "application_name": "rbcapp1",
  "application_status": "DOWN",
  "services": {
    "httpd": "UP",
    "postgresql": "UP",
    "rabbitMQ": "DOWN"
  },
  "down_services": ["rabbitMQ"]
}
```

---

### 2. Submit JSON File

**POST** `http://127.0.0.1:8000/add`

- Payload: `.json` file

**Sample Response:**

```json
{
  "ok": true,
  "index": "rbcapp1-health"
}
```

---

### 3. Return Application Status

**GET** `http://127.0.0.1:8000/healthcheck/<service_name>`

- Replace `<service_name>` with `httpd`, `rabbitMQ`, or `postgresql`.

**Sample Response:**

```json
{
  "service_name": "postgresql",
  "service_status": "UP",
  "host_name": "DESKTOP-C3R9BHC",
  "timestamp": "2026-01-30T11:38:25.793485+00:00"
}
```

---

# Ansible Usage

## 1. Install Ansible

- **WSL/Linux:**
  ```sh
  sudo apt update
  sudo apt install ansible
  ```

If not installed, install Ansible.

## 2. Run Playbooks

- **Verify Install:**
  ```sh
  ansible-playbook ansible/assignment.yml -i ansible/inventory.ini -e action=verify_install
  ```
- **Check Disk:**
  ```sh
  ansible-playbook ansible/assignment.yml -i ansible/inventory.ini -e action=check-disk
  ```
- **Check Status:**
  ```sh
  ansible-playbook ansible/assignment.yml -i ansible/inventory.ini -e action=check-status -e monitor_api_base=http://localhost:8000
  ```

> **Note:**  
> If running locally, update `ansible/inventory.ini` to set `host1`, `host2`, `host3` as `127.0.0.1` and add:
>
> ```
> [all:vars]
> ansible_connection=local
> ansible_become=true
> ```

---

## Test 3: Sales Data

- Sample CSV file: `input/sales_data.csv`
- Run:
  ```sh
  python3 sales_data.py
  ```
