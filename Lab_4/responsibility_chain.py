class Handler:
    def __init__(self):
        self.next_handler = None

    def set_next_handler(self, handler):
        self.next_handler = handler

    def handle_request(self, request):
        if self.next_handler is not None:
            self.next_handler.handle_request(request)
        else:
            print("Nobody can handle the request")

class Mechanic(Handler):
    def handle_request(self, request):
        if request == "engine":
            print("Mechanic handles the request")
        else:
            super().handle_request(request)

class Electrician(Handler):
    def handle_request(self, request):
        if request == "electronics":
            print("Electrician handles the request")
        else:
            super().handle_request(request)

mechanic = Mechanic()
electrician = Electrician()

mechanic.set_next_handler(electrician)

mechanic.handle_request("engine")
mechanic.handle_request("electronics")
mechanic.handle_request("body")