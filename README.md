# Dev-tools

Dev-tools is a **web-based developer utilities application** built using **Python**.  
It provides a collection of tools useful for developers through a simple web UI.

The application is fully **containerized using Docker**, making it easy to deploy on any Virtual Machine or cloud server.

---

## 🧱 Tech Stack

- **Python 3**
- **Flask (or similar Python web framework)**
- **HTML / CSS / JS**
- **Docker**

---

## 📁 Project Structure
Dev-tools/
├── data/
├── static/
│ └── logos/
├── templates/
├── app.py
├── devtools_app.py
├── requirements.txt
├── Dockerfile
└── README.md


---

## 🐳 Docker Deployment (Recommended)

### 🔧 Prerequisites

- Docker installed on your system or VM
- Git installed

---

## 📥 Clone the Repository

```bash
git clone https://github.com/sravan123-456/Dev-tools.git
cd Dev-tools

🏗️ Build the Docker Image
docker build -t dev-tools-app .

▶️ Run the Docker Container
docker run -d -p 5000:5000 --name dev-tools -v <path to data folder in the repo>:/data dev-tools-app

🌐 Access the Application

Open your browser and navigate to:

http://<VM_IP>:5000

By default it will get readonly access to add new app login via admin and add the apps
http://<VM_IP>:5000/login
username: admin
password: admin123

