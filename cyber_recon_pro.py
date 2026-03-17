import socket
import threading
import requests
import whois
from reportlab.pdfgen import canvas
import tkinter as tk
from tkinter import scrolledtext
from concurrent.futures import ThreadPoolExecutor

report_data = []

def scan_port(target, port, output):

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    result = sock.connect_ex((target, port))

    if result == 0:
        msg = f"[OPEN] Port {port}\n"
        output.insert(tk.END, msg)
        report_data.append(msg)

    sock.close()

from concurrent.futures import ThreadPoolExecutor

def port_scan(target, output):

    output.insert(tk.END,"\n[+] Fast port scan...\n")

    ports = range(1,1024)

    def scan(port):

        sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        sock.settimeout(0.5)

        if sock.connect_ex((target,port)) == 0:

            msg = f"[OPEN] Port {port}\n"

            output.insert(tk.END,msg)

            report_data.append(msg)

        sock.close()

    with ThreadPoolExecutor(max_workers=200) as executor:

        executor.map(scan, ports)

def subdomain_scan(domain, output):

    output.insert(tk.END, "\n[+] Subdomain scan...\n")

    wordlist = ["www","mail","ftp","dev","admin","api","test"]

    for sub in wordlist:

        subdomain = f"{sub}.{domain}"

        try:

            socket.gethostbyname(subdomain)

            msg = f"[FOUND] {subdomain}\n"

            output.insert(tk.END, msg)

            report_data.append(msg)

        except:
            pass

def detect_cms(url, output):

    output.insert(tk.END, "\n[+] CMS detection...\n")

    try:

        r = requests.get(url)

        if "wp-content" in r.text:
            msg = "[CMS] WordPress detected\n"

        elif "Joomla" in r.text:
            msg = "[CMS] Joomla detected\n"

        elif "Drupal.settings" in r.text:
            msg = "[CMS] Drupal detected\n"

        else:
            msg = "[CMS] Not detected\n"

        output.insert(tk.END, msg)

        report_data.append(msg)

    except:
        output.insert(tk.END,"Connection error\n")

def whois_lookup(domain, output):

    output.insert(tk.END,"\n[+] WHOIS lookup...\n")

    try:

        w = whois.whois(domain)

        msg = f"Registrar: {w.registrar}\n"

        output.insert(tk.END,msg)

        report_data.append(msg)

    except:

        output.insert(tk.END,"WHOIS failed\n")

def phishing_check(url, output):

    output.insert(tk.END,"\n[+] Phishing analysis...\n")

    score = 0

    if "@" in url:
        score += 1

    if len(url) > 75:
        score += 1

    if url.count("//") > 1:
        score += 1

    if score >= 2:
        msg = "[ALERT] Suspicious phishing indicators\n"
    else:
        msg = "[OK] URL appears safe\n"

    output.insert(tk.END,msg)

    report_data.append(msg)

def save_pdf():

    pdf = canvas.Canvas("security_report.pdf")

    y = 800

    for line in report_data:

        pdf.drawString(50,y,line.strip())

        y -= 20

    pdf.save()

    print("PDF report generated")

def start_scan():

    domain = entry.get()

    url = "http://" + domain

    ip = socket.gethostbyname(domain)

    port_scan(ip, output)

    subdomain_scan(domain, output)

    detect_cms(url, output)

    whois_lookup(domain, output)

    phishing_check(url, output)

root = tk.Tk()

root.title("CyberRecon Pro")

root.configure(bg="black")

label = tk.Label(root,text="Target Domain",fg="lime",bg="black")
label.pack()

entry = tk.Entry(root,width=40,bg="black",fg="lime")
entry.pack()

scan_btn = tk.Button(root,text="Start Scan",command=start_scan,bg="black",fg="lime")
scan_btn.pack()

report_btn = tk.Button(root,text="Generate PDF Report",command=save_pdf,bg="black",fg="lime")
report_btn.pack()

output = scrolledtext.ScrolledText(root,width=90,height=30,bg="black",fg="lime")
output.pack()

root.mainloop()

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import pandas as pd

def phishing_ml(url, output):

    data = pd.read_csv("phishing_dataset.csv")

    vectorizer = CountVectorizer()

    X = vectorizer.fit_transform(data["url"])

    y = data["label"]

    model = MultinomialNB()

    model.fit(X,y)

    test = vectorizer.transform([url])

    prediction = model.predict(test)

    if prediction[0] == 1:
        output.insert(tk.END,"[ALERT] AI detected phishing\n")
    else:
        output.insert(tk.END,"[OK] AI considers URL safe\n")