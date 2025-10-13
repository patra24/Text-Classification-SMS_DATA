import pandas as pd
import numpy as np
import seaborn as sns

sms_df = pd.read_table(r'C:\Desktop\Full stack Data Science with AI\NLP\Practice\TextClassification-SMS\sms.tsv', 
                        header=None, names=['label','message'])

print(sms_df.shape)


sms_df.sample(n=5)
