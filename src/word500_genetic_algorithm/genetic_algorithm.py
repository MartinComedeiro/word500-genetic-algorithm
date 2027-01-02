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

    def fitness(self, word):
        score = 0
        remaining = list(self.solution)

        # Primero puntuamos las letras en la posición correcta con un score de 2.
        for index, letter in enumerate(word):
            if letter == self.solution[index]:
                score += 2
                remaining.remove(letter)

        # Después puntuamos letras correctas en otra posición con un score de 1.
        for index, letter in enumerate(word):
            if letter != self.solution[index] and letter in remaining:
                score += 1
                remaining.remove(letter)

        return score


    #calcula la puntuación de todas las palabras de la población y las ordena de mayor a menor según su puntuación
    def evaluate_population(self):
        evaluated = []

        #lista de tuplas (palabra, puntuación)
        for word in self.population:
            score = self.fitness(word)
            evaluated.append((word, score))

        evaluated.sort(key=lambda result: result[1], reverse=True)
        return evaluated