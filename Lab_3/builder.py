class Pizza:
    def __init__(self):
        self.dough = None
        self.sauce = None
        self.topping = None

    def __str__(self):
        return f"Pizza: {self.dough}, {self.sauce}, {self.topping}"

class PizzaBuilder:
    def __init__(self):
        self.pizza = Pizza()

    def build_dough(self):
        raise NotImplementedError

    def build_sauce(self):
        raise NotImplementedError

    def build_topping(self):
        raise NotImplementedError

    def get_result(self):
        return self.pizza

class HawaiianPizzaBuilder(PizzaBuilder):
    def build_dough(self):
        self.pizza.dough = "cross"

    def build_sauce(self):
        self.pizza.sauce = "mild"

    def build_topping(self):
        self.pizza.topping = "ham+pineapple"

class PizzaDirector:
    def __init__(self, builder):
        self.builder = builder

    def construct_pizza(self):
        self.builder.build_dough()
        self.builder.build_sauce()
        self.builder.build_topping()

builder = HawaiianPizzaBuilder()
director = PizzaDirector(builder)

director.construct_pizza()

print(builder.get_result())