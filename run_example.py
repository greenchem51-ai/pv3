
from pv_model import run_case
import pandas as pd

# Example: client can modify these values
cases = [
    ("Black example", 78.0, 0.05, "metal_box", False),
    ("Cool example", 38.0, 0.45, "TiO2", False)
]

results = []
for name, T_roof, albedo, pigment, bifacial in cases:
    res = run_case(name, T_roof, albedo, pigment=pigment, is_bifacial=bifacial)
    results.append(res)

df = pd.DataFrame(results)
print(df[['case','T_roof_input_C','T_module_C','eta_at_T_fraction','irradiance_gain']])
df.to_csv('example_run.csv', index=False)
