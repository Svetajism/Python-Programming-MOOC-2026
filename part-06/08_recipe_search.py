# second solution
class Recipe:
    def __init__(self, name, time, ingredients):
        self.name = name
        self.time = int(time)
        self.ingredients = [i.lower() for i in ingredients]

    def __str__(self):
        return f"{self.name}, preparation time {self.time} min"


class RecipeBook:
    def __init__(self, filename: str):
        self.recipes = []
        with open(filename) as f:
            blocks = f.read().strip().split("\n\n")
            for block in blocks:
                name, time, *ingredients = block.split("\n")
                self.recipes.append(Recipe(name, time, ingredients))

    def search_by_name(self, word: str):
        found = [
            recipe.name
            for recipe in self.recipes
            if word.lower() in recipe.name.lower()
        ]
        return found

    def search_by_time(self, prep_time: int):
        found = [str(recipe) for recipe in self.recipes if recipe.time <= prep_time]
        return found

    def search_by_ingredient(self, ingredient: str):
        found = [
            str(recipe) for recipe in self.recipes if ingredient in recipe.ingredients
        ]
        return found


# test second option:
if __name__ == "__main__":
    book1 = RecipeBook("recipes1.txt")
    book2 = RecipeBook("recipes2.txt")

    print(book1.search_by_name("cake"))  # ['Pancakes', 'Cake pops']
    print(book2.search_by_name("cake"))  # ['Coconut cake']

    print(book1.search_by_time(30))  # Pancakes 15 мин, Tofu rolls 30 мин
    print(book2.search_by_time(5))  # Strawberry trifle 2 мин

    print(book1.search_by_ingredient("eggs"))  # Pancakes, Meatballs, Cake pops
    print(book2.search_by_ingredient("fish"))  # Almond fish 45 мин
    print(book1.search_by_ingredient("e"))  # []


# ----------------------------------------------------------------------
# first solution
# def read_and_normalise(filename: str):
#     with open(filename) as f:
#         blocks = f.read().strip().split("\n\n")
#         recipes = []
#         for block in blocks:
#             recipes.append(block.split("\n"))
#     return recipes


# def search_by_name(filename: str, word: str):
#     recipes = read_and_normalise(filename)
#     searched_name = []
#     for recipe in recipes:
#         name = recipe[0]
#         if word.lower() in name.lower():
#             searched_name.append(name)
#     return searched_name


# def search_by_time(filename: str, prep_time: int):
#     recipes = read_and_normalise(filename)
#     searched_time = []
#     for recipe in recipes:
#         name = recipe[0]
#         time = int(recipe[1])
#         if time <= prep_time:
#             searched_time.append(f"{name}, preparation time {time} min")
#     return searched_time


# def search_by_ingredient(filename: str, ingredient: str):
#     recipes = read_and_normalise(filename)
#     searched_ingredient = []
#     for recipe in recipes:
#         name = recipe[0]
#         time = int(recipe[1])
#         ingredients = recipe[2:]
#         if ingredient.lower() in ingredients:
#             searched_ingredient.append(f"{name}, preparation time {time} min")
#     return searched_ingredient


# test
# if __name__ == "__main__":
#     found_recipes = search_by_name("recipes1.txt", "cake")
#     for recipe in found_recipes:
#         print(recipe)
#     print()
#     found_recipes = search_by_time("recipes1.txt", 20)
#     for recipe in found_recipes:
#         print(recipe)
#     print()
#     found_recipes = search_by_ingredient("recipes1.txt", "eggs")
#     for recipe in found_recipes:
#         print(recipe)
