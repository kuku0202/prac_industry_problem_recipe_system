class ReceipeSystem:
    def __init__(self):
        self.hash_map = {}
        self.next_id = 0

    def add_receipe(self, name, steps, ingredients):
        """
        Add a new recipe to the in-memory DATABASE.

        Args:
            name: Recipe name (string).
            steps: Sequence of steps or string (implementation choice).
            ingredients: Sequence of ingredients or string (implementation choice).

        Returns:
            A new recipe id in the form "recipe<number>" if added, or None if the
            name already exists.
        """
        self.next_id += 1
        for _, recipe in self.hash_map.items():
            if recipe["name"].lower() == name.lower():
                return None
        key = "recipe" + str(self.next_id)
        self.hash_map[key] = {"name": name, "steps": steps, "ingredients": ingredients}
        return key

    def get_receipe(self, name):
        """
        Look up a recipe by name.

        Args:
            name: Recipe name (string).

        Returns:
            A list [name, ingredients_csv, steps_csv] when found.
            If ingredients or steps are empty, the corresponding entry is "".
            If no recipe is found, return an empty list.
        """
        for _, recipe in self.hash_map.items():
            if recipe["name"].lower() == name.lower():
                return [
                    recipe["name"],
                    ",".join(recipe["ingredients"]),
                    ",".join(recipe["steps"]),
                ]
        return []

    def update_reciepe(self, receiptid, name, ingredients, steps):
        """
        Update a recipe by id, with name consistency validation.

        Args:
            receiptid: Recipe id (string).
            name: Recipe name (string) to validate against stored name.
            ingredients: New ingredients.
            steps: New steps.

        Returns:
            True if updated, False if id not found or name mismatch.
        """
        if receiptid not in self.hash_map or (
            name.lower().startswith(self.hash_map[receiptid]["name"].lower()) is False
            and name.lower().endswith(self.hash_map[receiptid]["name"].lower()) is False
        ):
            return False
        self.hash_map[receiptid] = {
            "name": name,
            "ingredients": ingredients,
            "steps": steps,
        }
        return True

    def del_receipe(self, receiptid):
        """
        Delete a recipe by id.

        Args:
            receiptid: Recipe id (string).

        Returns:
            True if deleted, False if id not found.
        """
        if receiptid not in self.hash_map:
            return False
        del self.hash_map[receiptid]
        return True

    def search_receipe(self, ingredient):
        """
        Search for recipes by ingredient.

        Args:
            ingredient: Ingredient name (string).

        Returns:
            A list of recipe ids that contain the ingredient.
        """
        res = []
        for recipe_id, recipe in self.hash_map.items():
            if any(ingredient.lower() == ing.lower() for ing in recipe["ingredients"]):
                res.append((recipe_id, len(recipe["ingredients"]), recipe["name"]))
        res = sorted(res, key=lambda x: (x[1], x[2]))
        res = [x[0] for x in res]
        return res

    def list_receipes(self, order):
        if order == "ingredients":
            res = sorted(
                self.hash_map, key=lambda x: (len(self.hash_map[x]["ingredients"]), x)
            )
        else:
            res = sorted(self.hash_map, key=lambda x: (self.hash_map[x]["name"], x))
        return res
