from pyECLAT import ECLAT
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv('/content/Market_Basket_Optimisation.csv',header=None)

eclat_instance=ECLAT(data=df,verbose=True)

print(eclat_instance.uniq_)

get_ECLAT_indexes,get_ECLAT_supports=eclat_instance.fit(
    min_support=0.02,
    min_combination=1,
    max_combination=3,
    separator=', ',
    verbose=True)

print(get_ECLAT_indexes)
print(get_ECLAT_supports)