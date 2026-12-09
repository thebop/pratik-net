# Pratik-Net — site Flask pour Azure App Service

## Tester localement
```bash
python -m venv .venv
# Windows : .venv\Scripts\activate
# macOS/Linux : source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Ouvrir http://127.0.0.1:8000

## Déployer sur Azure App Service
1. Créer une Web App Linux avec Python 3.11 ou 3.12.
2. Déployer le contenu du ZIP.
3. Dans Configuration > General settings > Startup Command, saisir :
   `gunicorn --bind=0.0.0.0:8000 app:app`
4. Enregistrer puis redémarrer l’application.

## Personnaliser
Dans `app.py`, modifier le dictionnaire `COMPANY` : téléphone, courriel, URL Facebook et secteur desservi.

## Formulaire
Sans base de données, le formulaire prépare un courriel dans le logiciel de messagerie du visiteur. Il n'envoie pas automatiquement et ne stocke aucune demande. Pour recevoir les demandes directement depuis le site, il faudra connecter un service de courriel.

## Images
Les photos de démonstration sont chargées depuis Unsplash. Remplace-les par des photos de Pratik-Net que l'entreprise est autorisée à utiliser.
