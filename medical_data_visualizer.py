import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1
df = pd.read_csv('medical_examination.csv')

# 2
df['height_meters'] = df['height'] / 100 #transforming the height from cm to m  
print(df['height_meters'].head()) #showing the height in meters, to guarantee that the code worked
df['bmi'] = df['weight'] / df['height_meters']**2 #making the bmi calculation
df['overweight'] = (df['bmi'] > 25).astype(int) #the function astype(int) transform the true and the false into integers, being 0 for NOT overweight and 1 for overweight
print(df['overweight'].head()) #printing the 5 first rows of this new colunm 


# 3
def normalize_value(good): #using an if and else to set the condition: if it is 1, transform it into 0, and if it is greater than 1, transform it into 1
    if good == 1: 
        return 0 #transforming the values that were previously equal to 1 into 0 → which would be the ‘good’ case.
    else:
        return 1 #values greater then one are now = 1

df['cholesterol'] = df['cholesterol'].apply(normalize_value) #applying the if/else condition to the cholestoral df
print(df['cholesterol'].head())
df['gluc'] = df['gluc'].apply(normalize_value) #applying the if/else condition to the gluc df
print(df['gluc'].head())

# 4
def draw_cat_plot(): 
    # 5
    variables = ['active', 'alco', 'cholesterol', 'gluc', 'overweight', 'smoke'] #creating a variable that is a list (in the correct order -> the one that is expected in the tests), and that will be used in the function
    df_cat = pd.melt(df, id_vars=['cardio'], value_vars=variables, var_name='variable', value_name='value')
    #id_vars= to identify which colunms i want to be fixed in the nem df
    #value_vars= to identify which variables i will bring from the old df to the new one
    #var_name= the name i'm using to identify the colunm of the variables 
    #value_name= the name i'm using to identify the colunm of the values
    print(df_cat.head())


    # 6
    df_cat = df_cat.value_counts(['cardio', 'variable', 'value']).reset_index(name='total')
    #.value_counts() = show the counts of each feature
    #.reset_index() = transform the indice back into colunms, since when we do the value_counts, it turns into a series, and we need a df. To name this colunm, i putted name="counts" (that is the total amount of times the data in that row were combinated)
    print(df_cat.head())
    

    # 7
   #it's written after the "=" in the step 8


    # 8
    fig = sns.catplot(data=df_cat, x="variable", y="total", hue='value', hue_order=[0, 1], col="cardio", kind="bar", order=variables).fig
#data = selecting the df we are going to use (in this case, df_cat)
#x = axis x
#y = axis y 
#hue = for each variable, we will get two bars, one for value=0 and one for value=1
#hue_order = guarantees that one color always represents the "good" = 0 and the other color represents the "else"/"bad" = 1
#col = the title of the chart
#kind = the kind of chart i'm making, in this case is bar
#order = guarantees that the variables are going to be in the right sequence (the same sequence as expected by the tests)

    # 9
    fig.savefig('catplot.png')
    return fig


# 10
def draw_heat_map():
    # 11
    df_heat = df[
    (df['ap_lo'] <= df['ap_hi']) & # keep rows where diastolic (ap_lo) <= systolic (ap_hi)
    # removing height/weight outliers (outside 2.5th–97.5th percentile):
    (df['height'] >= df['height'].quantile(0.025)) &
    (df['height'] <= df['height'].quantile(0.975)) &
    (df['weight'] >= df['weight'].quantile(0.025)) &
    (df['weight'] <= df['weight'].quantile(0.975))]


    # 12
    df_heat = df_heat.drop(columns=['height_meters', 'bmi']) #this two colunms that i created previously were influencing in the results of the correlation, causing a failure. Because of that, we have to take it off of the df
    corr = df_heat.corr(numeric_only=True) #calculating the correlation matrix, with only numeric values because otherwhise, it could impact in the results (returning a warning or something like that)
    print("Correlation matrix is : ")
    print(corr)

    # 13
    mask = np.triu(corr) #creating a mask for the upper triangle of the matrix



    # 14
    fig, ax = plt.subplots() #setting up the matplotlib figure

    # 15
    sns.heatmap(data = corr, vmin=None, vmax=1, cmap='viridis', center=0, robust=False, annot=True, fmt='.1f', annot_kws=None, linewidths=5, linecolor='white', cbar=True, cbar_kws=None, cbar_ax=None, square=False, xticklabels='auto', yticklabels='auto', mask=mask)
#data=corr: the df that will be used is the one with the correlation matrix
#center=0: color scale centered at 0
#annot=True: write the values on the heatmap cells
#fmt='.1f': show numbers with 1 decimal (matches test expectations)
#linewidths/linecolor: grid lines for readability
#mask=mask: hide upper triangle
#cmap='viridis': colormap 


    # 16
    fig.savefig('heatmap.png')
    return fig
