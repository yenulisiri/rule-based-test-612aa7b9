class Button:
    def __init__(self, label: str="", actionCommand: str="", type: str="", _click_handler: Callable=None):
        self.label = label
        self.actionCommand = actionCommand
        self.type = type
        self._click_handler = _click_handler
    def onClick(self):
        if self._click_handler:
            if self.type in ("DIGIT", "OPERATOR"):
                self._click_handler(self.actionCommand)
            elif self.type in ("DECIMAL", "EQUALS", "CLEAR"):
                self._click_handler()
            else:
                print(f"Button '{self.label}' clicked with unhandled type '{self.type}'.")
        else:
            print(f"Button '{self.label}' clicked, but no handler registered.")

class Display:
    def __init__(self, currentText: str=""):
        self.currentText = currentText
    def setText(self, newText: str):
        self.currentText = new_text

class CalculatorSystem:
    def __init__(self, currentInput: str="", storedOperand: double=None, currentOperator: char=None, displayValue: str="", isErrorState: boolean=None, maxDigits: int=0, displayRef: Display=None, waitingForNewInput: boolean=None, lastResult: double=None, lastOperand2: double=None, 1=None):
        self.currentInput = currentInput
        self.storedOperand = storedOperand
        self.currentOperator = currentOperator
        self.displayValue = displayValue
        self.isErrorState = isErrorState
        self.maxDigits = maxDigits
        self.displayRef = displayRef
        self.waitingForNewInput = waitingForNewInput
        self.lastResult = lastResult
        self.lastOperand2 = lastOperand2
        self.1 = 1
    def processDigit(self, digit: char):
        if self.isErrorState:
            self.clear_state() # Reset state after an error
            return
        if self.waitingForNewInput:
            self.currentInput = digit
            self.waitingForNewInput = False
        else:
            if len(self.currentInput.replace('.', '')) >= self.maxDigits and digit != '.':
                self.handleOverflow()
                return
            self.currentInput += digit
        self.displayValue = self.currentInput
        self.updateDisplay(self.displayValue)
    def processOperator(self, operator: char):
        if self.isErrorState:
            return
        try:
            current_val = float(self.currentInput)
        except ValueError:
            self.handleOverflow() # Handle cases like '.+'
            return
        if self.currentOperator is not None:
            self._perform_calculation(current_val)
            if self.isErrorState: return
            self.storedOperand = self.lastResult # Result becomes the first operand for the next operation
        else:
            self.storedOperand = current_val
        self.currentOperator = operator
        self.waitingForNewInput = True # Next digit input will start a new number
        self.displayValue = f"{self.storedOperand} {self.currentOperator}"
        self.updateDisplay(self.displayValue)
    def processDecimal(self):
        if self.isErrorState:
            self.clear_state() # Reset state after an error
            return
        if self.waitingForNewInput:
            self.currentInput = "0." # Start a new decimal number
            self.waitingForNewInput = False
        elif "." not in self.currentInput:
            self.currentInput += "."
        self.displayValue = self.currentInput
        self.updateDisplay(self.displayValue)
    def processEquals(self):
        if self.isErrorState:
            return
        if self.currentOperator is None:
            self.updateDisplay(self.displayValue)
            return
        try:
            current_operand2 = float(self.currentInput)
        except ValueError:
            self.handleOverflow() # Malformed input like "5+" then "="
            return
        self._perform_calculation(current_operand2)
        if self.isErrorState: return
        self.currentInput = str(self.lastResult) # Result becomes the current input
        self.storedOperand = self.lastResult # Result becomes the new stored operand for subsequent operations
        self.currentOperator = None # Operation is complete
        self.waitingForNewInput = True # Next digit will start a new input
        self.displayValue = self.currentInput
        self.updateDisplay(self.displayValue)
    def processClear(self):
        self.clear_state()
    def handleDivisionByZero(self):
        self.isErrorState = True
        self.displayValue = "Error: Divide by Zero"
        self.displayRef.setText(self.displayValue)
    def handleOverflow(self):
        self.isErrorState = True
        self.displayValue = "Overflow"
        self.displayRef.setText(self.displayValue)
    def updateDisplay(self, value: str):
        if self.isErrorState:
            return
        formatted_value = str(value)
        if '.' in formatted_value:
            integer_part = formatted_value.split('.')[0]
            if len(integer_part) > self.maxDigits:
                self.handleOverflow() # Integer part alone is too large
                return
            if len(formatted_value) > self.maxDigits + 1: # +1 for the decimal point
                formatted_value = formatted_value[:self.maxDigits + 1] # Simple truncation
        elif len(formatted_value) > self.maxDigits:
            self.handleOverflow() # Integer is too large
            return
        self.displayRef.setText(formatted_value)

class CalculatorUI:
    def __init__(self, calculatorSystem: CalculatorSystem=None, displayComponent: Display=None, 1=None, many=None, 1=None):
        self.calculatorSystem = calculatorSystem
        self.displayComponent = displayComponent
        self.1 = 1
        self.many = many
        self.1 = 1
    def createButtons(self):
        buttons_config = [ ("7", "DIGIT"), ("8", "DIGIT"), ("9", "DIGIT"), ("/", "OPERATOR"), ("4", "DIGIT"), ("5", "DIGIT"), ("6", "DIGIT"), ("*", "OPERATOR"), ("1", "DIGIT"), ("2", "DIGIT"), ("3", "DIGIT"), ("-", "OPERATOR"), ("0", "DIGIT"), (".", "DECIMAL"), ("=", "EQUALS"), ("+", "OPERATOR"), ("C", "CLEAR")    ]
        for label, type_name in buttons_config:
            self.button_instances[label] = Button(label, label, type_name)
        print("CalculatorUI: Buttons created.")
    def registerListeners(self):
        for label, btn_obj in self.button_instances.items():
            if btn_obj.type == "DIGIT":
                btn_obj._click_handler = lambda cmd=label: self.calculatorSystem.processDigit(cmd)
            elif btn_obj.type == "OPERATOR":
                btn_obj._click_handler = lambda cmd=label: self.calculatorSystem.processOperator(cmd)
            elif btn_obj.type == "DECIMAL":
                btn_obj._click_handler = self.calculatorSystem.processDecimal
            elif btn_obj.type == "EQUALS":
                btn_obj._click_handler = self.calculatorSystem.processEquals
            elif btn_obj.type == "CLEAR":
                btn_obj._click_handler = self.calculatorSystem.processClear
            else:
                print(f"CalculatorUI: No specific listener logic for button type '{btn_obj.type}'.")
            print(f"CalculatorUI: Registered listener for '{label}' button of type '{btn_obj.type}'.")
    def updateDisplay(self, value: str):
        self.displayComponent.setText(value)

if __name__ == "__main__":
    calculator_system = CalculatorSystem()
    display = Display()
    try:
        calculator_ui = CalculatorUI(calculator_system, display)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator_system') and getattr(calculator_ui, 'calculator_system', None) is None:
        setattr(calculator_ui, 'calculator_system', calculator_system)
    if hasattr(calculator_ui, 'display_component') and getattr(calculator_ui, 'display_component', None) is None:
        setattr(calculator_ui, 'display_component', display)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

