class BrowserHistory:
    def __init__(self):
        self.back_stack = []
        self.forward_stack = []
        self.current = None

    def visit(self, page):
        if self.current:
            self.back_stack.append(self.current)
        self.current = page
        self.forward_stack.clear()

    def back(self):
        if self.back_stack:
            self.forward_stack.append(self.current)
            self.current = self.back_stack.pop()

    def forward(self):
        if self.forward_stack:
            self.back_stack.append(self.current)
            self.current = self.forward_stack.pop()

    def get_current_page(self):
        return self.current

history = BrowserHistory()
history.visit("A")
history.visit("B")
history.visit("C")
history.back()
history.forward()
print("Current Page:", history.get_current_page())