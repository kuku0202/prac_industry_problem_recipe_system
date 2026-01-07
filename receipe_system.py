class ReceipeSystem:
    def __init__(self):
        # add anything you need here

    def add_receipe(self, name, steps, ingredients):
        """
        Add a new recipe to the in-memory database.

        Args:
            name: Recipe name (string).
            steps: List of steps (list of strings).
            ingredients: List of ingredients (list of strings).

        Returns:
            A new recipe id in the form "recipe<number>" if added, or None if the
            name already exists.
        """
        raise NotImplementedError("Implement add_receipe")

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
        raise NotImplementedError("Implement get_receipe")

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
        raise NotImplementedError("Implement update_reciepe")

    def del_receipe(self, receiptid):
        """
        Delete a recipe by id.

        Args:
            receiptid: Recipe id (string).

        Returns:
            True if deleted, False if id not found.
        """
        raise NotImplementedError("Implement del_receipe")

    def search_receipe(self, ingredient):
        """
        Search for recipes by ingredient.

        Args:
            ingredient: Ingredient name (string).

        Returns:
            A list of recipe ids that contain the ingredient.
        """
        raise NotImplementedError("Implement search_receipe")

    def list_receipes(self, order):
        """
        List recipe ids in the requested order.

        Args:
            order: "ingredients" to sort by ingredient count, or "name" to sort
                by name (lexicographic). Break ties by recipe id.

        Returns:
            A list of recipe ids.
        """
        raise NotImplementedError("Implement list_receipes")
