class PIDController:
    def __init__(self, P, I, D):
        self.P = P
        self.I = I
        self.D = D
        self.integralSum = 0

    def Output(self, error):
        PropTerm = self.P * error
        self.integralSum += error
        IntegTerm = self.I * self.integralSum
        # derivative term
        DerivTerm = 0
        return PropTerm + IntegTerm + DerivTerm
    
    def Reset(self):
        self.integralSum = 0

