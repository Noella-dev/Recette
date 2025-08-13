from typing import List, Dict
from models import Recette, Ingredient

class GestionnaireRecettes:
    """Classe principale gérant les recettes et les contraintes"""
    
    def __init__(self):
        """Initialise le gestionnaire avec des listes vides"""
        self.recettes: List[Recette] = []
        self.ingredients_disponibles: Dict[str, Ingredient] = {}
    
    def ajouter_ingredient_stock(self, ingredient: Ingredient) -> None:
        """
        Ajoute ou met à jour un ingrédient dans le stock
        Si l'ingrédient existe déjà, sa quantité est augmentée
        """
        if ingredient.nom in self.ingredients_disponibles:
            existant = self.ingredients_disponibles[ingredient.nom]
            existant.quantite += ingredient.quantite
        else:
            self.ingredients_disponibles[ingredient.nom] = ingredient
    
    def ajouter_recette(self, recette: Recette) -> bool:
        """
        Ajoute une recette si tous les ingrédients sont disponibles
        Retourne True si l'ajout est réussi, False sinon
        """
        if self.verifier_disponibilite(recette):
            self.recettes.append(recette)
            return True
        return False
    
    def verifier_disponibilite(self, recette: Recette) -> bool:
        """
        Vérifie si tous les ingrédients nécessaires sont disponibles
        en quantité suffisante
        """
        for ingredient in recette.ingredients:
            if ingredient.nom not in self.ingredients_disponibles:
                return False
            if self.ingredients_disponibles[ingredient.nom].quantite < ingredient.quantite:
                return False
        return True
    
    def afficher_stock(self) -> None:
        """Affiche le stock actuel d'ingrédients"""
        print("\nStock actuel d'ingrédients:")
        for ingredient in self.ingredients_disponibles.values():
            print(f"- {ingredient}")
    
    def afficher_recettes(self) -> None:
        """Affiche toutes les recettes enregistrées"""
        print("\nRecettes enregistrées:")
        for recette in self.recettes:
            print(f"\n{recette.nom}:")
            print("Ingrédients:")
            for ingredient in recette.ingredients:
                print(f"- {ingredient}")
            print(f"Instructions:\n{recette.instructions}")
            
   
    def rechercher(self, terme):
        """Recherche des recettes et ingrédients contenant le terme donné"""
        resultat = {
            'recettes': [],
            'ingredients': []
        }
        
        # Recherche dans les recettes
        for recette in self.recettes:
            if terme.lower() in recette.nom.lower():
                resultat['recettes'].append(recette)
            else:
                # Recherche dans les ingrédients de la recette
                for ingredient in recette.ingredients:
                    if terme.lower() in ingredient.nom.lower():
                        resultat['recettes'].append(recette)
                        break
        
        # Recherche dans les ingrédients
        for nom, ingredient in self.ingredients_disponibles.items():
            if terme.lower() in nom.lower():
                resultat['ingredients'].append(ingredient)
        
        return resultat