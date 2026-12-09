import os
from urllib.parse import quote
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-key")

# Remplace ces coordonnées par celles de Pratik-Net.
COMPANY = {
    "name": "Pratik-Net",
    "phone_display": "(418) 000-0000",
    "phone_link": "+14180000000",
    "email": "info@pratik-net.ca",
    "facebook_url": "https://www.facebook.com/",
    "service_area": "Lévis, Québec et les environs",
}

SERVICES = [
    ("⌂", "Entretien résidentiel", "Un intérieur propre et accueillant : entretien régulier, cuisines, salles de bain et espaces de vie."),
    ("▦", "Entretien commercial", "Des espaces de travail propres et agréables pour vos employés, clients et visiteurs."),
    ("✦", "Grand ménage", "Un nettoyage en profondeur pour repartir sur de bonnes bases, selon vos besoins."),
    ("◇", "Nettoyage ponctuel", "Un coup de main à l’occasion ? Discutons d’un service adapté à votre situation."),
]

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        service = request.form.get("service", "").strip()
        message = request.form.get("message", "").strip()
        if not name or not email or not message:
            flash("Veuillez remplir votre nom, votre courriel et votre message.", "error")
            return redirect(url_for("home") + "#contact")
        subject = quote(f"Demande de soumission - {service or 'Pratik-Net'}")
        body = quote(f"Nom : {name}\\nCourriel : {email}\\nTéléphone : {phone}\\nService : {service}\\n\\nMessage :\\n{message}")
        return render_template("confirmation.html", company=COMPANY,
                               mailto=f"mailto:{COMPANY['email']}?subject={subject}&body={body}")
    return render_template("index.html", company=COMPANY, services=SERVICES)

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
