from dataclasses import dataclass
from typing import List, Dict

@dataclass
class Ingredient:
    """Classe représentant un ingrédient avec ses propriétés"""
    nom: str
    quantite: float
    unite: str
    
    def __str__(self) -> str:
        """Retourne une représentation string de l'ingrédient"""
        return f"{self.quantite} {self.unite} de {self.nom}"

@dataclass
class Recette:
    """Classe représentant une recette avec ses ingrédients et instructions"""
    nom: str
    ingredients: List[Ingredient]
    instructions: str
    
    def ajouter_ingredient(self, ingredient: Ingredient) -> None:
        """Ajoute un ingrédient à la recette"""
        self.ingredients.append(ingredient)
    
    def supprimer_ingredient(self, ingredient: Ingredient) -> None:
        """Supprime un ingrédient de la recette"""
        self.ingredients.remove(ingredient)