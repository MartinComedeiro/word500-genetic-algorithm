import random

class GeneticAlgorithm:
    POPULATION_SIZE = 60
    PARENTS_SIZE = 40

    def __init__(self, words, solution, population_size=60):
        self.words = list(set(words)) #set() para eliminar duplicados y después vuelve a convertirla en lista
        self.solution = solution
        self.population_size = population_size
        self.random = random.Random()
        self.population = []

    def create_initial_population(self):
        self.population = self.random.sample(self.words, self.population_size)

