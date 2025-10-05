# Dog Breed Program using Object-Oriented Programming

class Dog:
    # Class variable (common to all dogs)
    species = "Canine"
    
    # Constructor with two instance variables
    def __init__(self, breed, color):
        self.breed = breed
        self.color = color
    
    # Method to display dog details
    def display_info(self):
        print(f"Species: {Dog.species}")
        print(f"Breed: {self.breed}")
        print(f"Color: {self.color}")
        print("-" * 30)


# Create two Dog objects (different breeds)
dog1 = Dog("Labrador Retriever", "Golden")
dog2 = Dog("German Shepherd", "Black and Tan")

# Display details of each dog
print("Dog Details:\n")
dog1.display_info()
dog2.display_info()
