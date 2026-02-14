import numpy as np

print("""
P(B | J, M) for:

    B      E
     \\    /
      \\  /
       A
      / \\
     J   M
""")

p_b, p_e = 0.001, 0.002

p_a_be, p_a_bne, p_a_nbe, p_a_nbne = 0.95, 0.94, 0.29, 0.001

p_j_a, p_j_na = 0.90, 0.05
p_m_a, p_m_na = 0.70, 0.01

jm_a = p_j_a * p_m_a
jm_na = p_j_na * p_m_na

score_b = p_b * (
    p_e * (p_a_be * jm_a + (1 - p_a_be) * jm_na) +
    (1 - p_e) * (p_a_bne * jm_a + (1 - p_a_bne) * jm_na)
)

score_nb = (1 - p_b) * (
    p_e * (p_a_nbe * jm_a + (1 - p_a_nbe) * jm_na) +
    (1 - p_e) * (p_a_nbne * jm_a + (1 - p_a_nbne) * jm_na)
)

z = score_b + score_nb
result = score_b / z

print(f"score(B)  = {score_b:.8f}")
print(f"score(~B) = {score_nb:.8f}")
print(f"P(B|J,M)  = {result:.6f}")
