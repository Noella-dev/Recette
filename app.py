from flask import Flask, render_template, request, redirect, url_for
from werkzeug.middleware.dispatcher import DispatcherMiddleware
from werkzeug.wrappers import Response
from gestionnaire import GestionnaireRecettes
from models import Recette, Ingredient

app = Flask(__name__)
app.wsgi_app = DispatcherMiddleware(
    Response('Not Found', status=404),
    {'/': app.wsgi_app}
)

app = Flask(__name__)
gestionnaire = GestionnaireRecettes()

@app.route('/')
def accueil():
    """Page d'accueil de l'application"""
    return render_template('accueil.html', 
        recettes=gestionnaire.recettes,
        ingredients=gestionnaire.ingredients_disponibles)

@app.route('/ajouter_ingredient', methods=['POST'])
def ajouter_ingredient():
    """Ajoute un nouvel ingrédient au stock"""
    nom = request.form.get('nom')
    quantite = float(request.form.get('quantite'))
    unite = request.form.get('unite')
    
    ingredient = Ingredient(nom, quantite, unite)
    gestionnaire.ajouter_ingredient_stock(ingredient)
    return redirect(url_for('accueil'))

@app.route('/creer_recette', methods=['POST'])
def creer_recette():
    nom = request.form.get('nom')
    instructions = request.form.get('instructions')
    
    # Récupération des ingrédients
    ingredients_data = request.form.get('ingredients')
    recette = Recette(nom, [], instructions)
    
    if ingredients_data:
        # Séparation des ingrédients par ligne
        for ligne in ingredients_data.split('\n'):
            if ligne.strip():  # Vérifie si la ligne n'est pas vide
                try:
                    # Séparation du nom et de la quantité
                    parties = ligne.split(',')
                    if len(parties) >= 2:  # Vérifie qu'il y a au moins nom et quantité
                        nom_ingredient = parties[0].strip()
                        quantite = float(parties[1].strip())
                        ingredient = Ingredient(nom_ingredient, quantite, 'pièces')
                        recette.ajouter_ingredient(ingredient)
                except ValueError as e:
                    print(f"Erreur de format pour l'ingrédient: {ligne}")
                    return "Erreur de format dans les ingrédients", 400
    
    if gestionnaire.ajouter_recette(recette):
        return redirect(url_for('accueil'))
    return "Erreur: Impossible d'ajouter la recette", 400

@app.route('/rechercher', methods=['POST'])
def rechercher():
    terme = request.form.get('terme')
    if terme:
        resultat = gestionnaire.rechercher(terme)
        return render_template('accueil.html', 
                             resultat=resultat,
                             ingredients=gestionnaire.ingredients_disponibles)
    return redirect(url_for('accueil'))

if __name__ == '__main__':
    app.run(debug=True)