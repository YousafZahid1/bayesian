import numpy as np
import time

class Node:
    def __init__(self):
        pass

class BayesianNetwork:
    def __init__(self, p_g, p_o1_given_g, p_o1_given_not_g, p_o2_given_g, p_o2_given_not_g):
        self.P_G = np.array([1 - p_g, p_g])
        self.P_o1_given_G = np.array([p_o1_given_not_g, p_o1_given_g])
        self.P_o2_given_G = np.array([p_o2_given_not_g, p_o2_given_g])
    
    def find_prob(self):
        ## a) P(o2 | g, ~o1)
        P_o2_g_noto1 = f"{self.P_o2_given_G[1]:.4f}"
        
        ## b) P(g | o1, o2)
        numerator_b = self.P_G[1] * self.P_o1_given_G[1] * self.P_o2_given_G[1]
        denominator_b = (self.P_G[1] * self.P_o1_given_G[1] * self.P_o2_given_G[1] + 
                        self.P_G[0] * self.P_o1_given_G[0] * self.P_o2_given_G[0])
        P_g_o1_o2 = f"{numerator_b / denominator_b:.4f}"
        
        ## c) P(g | ~o1, o2)
        numerator_c = self.P_G[1] * (1 - self.P_o1_given_G[1]) * self.P_o2_given_G[1]
        denominator_c = (self.P_G[1] * (1 - self.P_o1_given_G[1]) * self.P_o2_given_G[1] + 
                        self.P_G[0] * (1 - self.P_o1_given_G[0]) * self.P_o2_given_G[0])
        P_g_noto1_o2 = f"{numerator_c / denominator_c:.4f}"
        
        ## d) P(g | ~o1, ~o2)
        numerator_d = self.P_G[1] * (1 - self.P_o1_given_G[1]) * (1 - self.P_o2_given_G[1])
        denominator_d = (self.P_G[1] * (1 - self.P_o1_given_G[1]) * (1 - self.P_o2_given_G[1]) + 
                        self.P_G[0] * (1 - self.P_o1_given_G[0]) * (1 - self.P_o2_given_G[0]))
        P_g_noto1_noto2 = f"{numerator_d / denominator_d:.4f}"
        
        ## e) P(o2 | o1)
        numerator_e = (self.P_G[1] * self.P_o1_given_G[1] * self.P_o2_given_G[1] + 
                      self.P_G[0] * self.P_o1_given_G[0] * self.P_o2_given_G[0])
        denominator_e = self.P_G[1] * self.P_o1_given_G[1] + self.P_G[0] * self.P_o1_given_G[0]
        P_o2_o1 = f"{numerator_e / denominator_e:.4f}"
        
        well_formatted_output = f"""P(o2 | g, ~o1) = {P_o2_g_noto1}
P(g | o1, o2) = {P_g_o1_o2}
P(g | ~o1, o2) = {P_g_noto1_o2}
P(g | ~o1, ~o2) = {P_g_noto1_noto2}
P(o2 | o1) = {P_o2_o1}
"""
        return well_formatted_output


# # Parameters from the image
# p_g = 0.6               # P(G)
# p_o1_given_g = 0.5      # P(o1|g)
# p_o1_given_not_g = 0.05 # P(o1|~g)
# p_o2_given_g = 0.75     # P(o2|g)
# p_o2_given_not_g = 0.25 # P(o2|~g)


p_g = np.double(input("Probability of G: "))
p_o1_given_g = np.double(input("Probability of o1 given G: "))
p_o1_given_not_g = np.double(input("Probability of o1 given not G: "))
p_o2_given_g = np.double(input("Probability of o2 given G: "))
p_o2_given_not_g = np.double(input("Probability of o2 given not G: "))


bn = BayesianNetwork(p_g, p_o1_given_g, p_o1_given_not_g, p_o2_given_g, p_o2_given_not_g)
value = bn.find_prob()

print("""
   G
  / \\
 o1  o2
""")
store = "o1 is dependent on G and o2 is dependent on G. The structure is:"
print(f"{store}")
print(value)