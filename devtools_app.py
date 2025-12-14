import os
import json
from flask import Blueprint, render_template, request, redirect, url_for, session, abort

devtools_bp = Blueprint("devtools", __name__, template_folder="templates")

DATA_DIR = "data"
DEVTOOLS_FILE = os.path.join(DATA_DIR, "devtools.json")
os.makedirs(DATA_DIR, exist_ok=True)

def admin_required():
   if not session.get("is_admin"):
       return redirect(url_for("login"))
# --- Utility functions ---
def load_links():
    if not os.path.exists(DEVTOOLS_FILE):
        with open(DEVTOOLS_FILE, "w") as f:
            json.dump([], f, indent=4)
        return []
    try:
        with open(DEVTOOLS_FILE, "r") as f:
            data = json.load(f)
            for item in data:
                if "suburls" not in item:
                    item["suburls"] = []
                if "logo" not in item:
                    item["logo"] = ""
            return data
    except (json.JSONDecodeError, FileNotFoundError):
        with open(DEVTOOLS_FILE, "w") as f:
            json.dump([], f, indent=4)
        return []

def save_links(data):
    with open(DEVTOOLS_FILE, "w") as f:
        json.dump(data, f, indent=4)

# --- Routes ---
@devtools_bp.route("/devtools")
def devtools_page():
    links = load_links()
    return render_template("index.html", links=links)

# Add a new app (name + optional logo, no main URL)
@devtools_bp.route("/add_link", methods=["POST"])
def add_link():
    admin_required()
    name = request.form.get("name", "").strip()
    logo = request.form.get("logo", "").strip()

    links = load_links()
    if name:
        links.append({
            "name": name,
            "logo": logo or "",
            "suburls": []
        })
        save_links(links)
    return redirect(url_for("devtools.devtools_page"))

@devtools_bp.route("/delete_link/<int:index>")
def delete_link(index):
    admin_required()
    links = load_links()
    if 0 <= index < len(links):
        del links[index]
        save_links(links)
    return redirect(url_for("devtools.devtools_page"))

# Add sub-URL
@devtools_bp.route("/add_suburl/<int:index>", methods=["POST"])
def add_suburl(index):
    admin_required()
    sub_name = request.form.get("sub_name", "").strip()
    sub_url = request.form.get("sub_url", "").strip()

    links = load_links()
    if 0 <= index < len(links):
        if sub_name and sub_url:
            links[index]["suburls"].append({"name": sub_name, "url": sub_url})
            save_links(links)
    return redirect(url_for("devtools.devtools_page"))

# Delete sub-URL
@devtools_bp.route("/delete_suburl/<int:index>/<int:subindex>")
def delete_suburl(index, subindex):
    admin_required()
    links = load_links()
    if 0 <= index < len(links):
        if 0 <= subindex < len(links[index]["suburls"]):
            del links[index]["suburls"][subindex]
            save_links(links)
    return redirect(url_for("devtools.devtools_page"))