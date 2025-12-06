import pandas as pd
df=pd.read_csv('SampleSuperstore.csv')
df['Profit_Margin'] = df['Profit'] / df['Sales']

negative_margin_orders=df[df['Profit_Margin'] < 0]

delivery_delay_loss=df[(df['Ship Mode'] == 'Standard Class') & (df['Profit_Margin'] < 0)]
total_loss=delivery_delay_loss['Profit'].sum()
region_returns=df.groupby('Region')['Profit_Margin'].mean().reset_index()



regionwise_returns=region_returns.sort_values(by='Profit_Margin')
print(regionwise_returns)
print(df[['Sales', 'Profit', 'Profit_Margin']].head())
print(negative_margin_orders[['Order ID', 'Sales', 'Profit', 'Profit_Margin']])
print(f'Total loss due to delivery delays: ${total_loss:.2f}')




