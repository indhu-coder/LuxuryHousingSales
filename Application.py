import pandas as pd
import pymysql
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.simplefilter(action='ignore', category=UserWarning)
filepath = "D:/Luxury Housing Sales/Luxury_Housing_Bangalore.csv"
df = pd.read_csv(filepath)


def get_booking_status(Possession_Status):
    if Possession_Status == "Ready to move":
        return "Booked"
    elif Possession_Status == "Under construction":
        return "Available"
    elif Possession_Status == "Launch":
        return "Pending"
    else:
        return "Unknown"

    


try:
  
   
    print(df.head())
    df.drop(columns=['Project_Name'], inplace=True)
    df['Micro_Market'] = df['Micro_Market'].str.upper()
    df['Developer_Name'] = df['Developer_Name'].str.upper()
    df['Ticket_Price_Cr'] = df['Ticket_Price_Cr'].str.replace('Cr', '').str.replace('₹', '')
    df["Booking_Status"] = df["Possession_Status"].apply(get_booking_status)
    df['Configuration'] = df['Configuration'].str.upper()
    df['Configuration'] = df['Configuration'].str.replace('+', '')
    df['Buyer_Comments'] = df['Buyer_Comments'].str.replace('!', '').str.replace('.', '')
   
    
   
   
    print(df.head())
    # # to find the missing values in all the columns
    print(df.isnull().sum())
    print(df.describe())
    print(df.info())
    print(df.duplicated().sum()) #To find the duplicate rows
    print(df[df.duplicated()]) #To display the duplicate rows
    print(df['Booking_Status'].value_counts())
    # drop the null values rows from column unit_size_sqft
    df['Buyer_Comments'] = df['Buyer_Comments'].dropna(axis = 0)
    # Fill missing values in 'Unit_Size_Sqft' and 'Amenity_Score' with their respective column means
    m = df['Amenity_Score'].mean()
    df['Amenity_Score'] = df['Amenity_Score'].fillna(m)
    df["Buyer_Comments"]= df["Buyer_Comments"].fillna("No comments")
    # Convert 'Purchase_Quarter' to datetime and extract year, month, and quarter
    df['Purchase_Quarter'] = pd.to_datetime(df['Purchase_Quarter'])
    df['Year'] = df['Purchase_Quarter'].dt.year
    df['Month'] = df['Purchase_Quarter'].dt.month
    df['Quarter'] = df['Purchase_Quarter'].dt.quarter
    df['Quarter'] = df['Quarter'].astype(str).str.replace('1', 'IV').str.replace('2', 'I').str.replace('3', 'II').str.replace('4', 'III')
    df['Avg_Traffic_Time_Min'] = pd.to_datetime(df['Avg_Traffic_Time_Min'])

    df['Ticket_Price_Cr'] = df['Ticket_Price_Cr'].astype(float)
    df['Ticket_Price_Cr'] = round(df['Ticket_Price_Cr'],2)
    #fill missing ticket_price_sqft with the typical value (median) of similar properties in the same micro_market and configuration
    # Impute both columns separately, based on City + Property_Type
    for col in ["Ticket_Price_Cr", "Unit_Size_Sqft"]:
      df[col] = df.groupby(["Micro_Market", "Configuration"])[col]\
                .transform(lambda x: x.fillna(x.median()))

    # transform() applies the function back to the original DataFrame’s shape (so you don’t lose rows).
    # lambda x: x.fillna(x.median()) means:
    # For each group, calculate the median of ticket_price_sqft.
    # Wherever the value is NaN, replace it with that group’s median.
    # Non-missing values remain unchanged.

  
  
except Exception as e:
  print('error=',e)


try:
    #connecting to MySQL database
    connection = pymysql.connect(host='localhost',user='root',password='12345')
    # Creating a cursor object using the cursor() method
    cursor = connection.cursor() 
    #creating a database
    query1 = f'CREATE DATABASE LuxuryHousingSales'
    cursor.execute(query1)
    connection.commit()
    print('Database created successfully')

    # using database
    Query2 = f'USE LuxuryHousingSales'
    cursor.execute(Query2)
    connection.commit()
    print('using database successfully')

    # # #creation of a table
    table_name = 'House_price_prediction'
    table_declaration = "(Property_ID VARCHAR(100),MICRO_MARKET VARCHAR(255),DEVELOPER_NAME VARCHAR(255),UNIT_SIZE_SQFT FLOAT,CONFIGURATION VARCHAR (50),TICKET_PRICE_CR FLOAT,TRANSACTION_TYPE VARCHAR(255),BUYER_TYPE VARCHAR(50),PURCHASE_QUARTER DATETIME,CONNECTIVITY_SCORE FLOAT,AMENITY_SCORE FLOAT,POSSESSION_STATUS VARCHAR(255),SALES_CHANNEL VARCHAR(255),NRI_BUYER VARCHAR(100),LOCALITY_INFRA_SCORE FLOAT,AVG_TRAFFIC_TIME_MIN DATETIME ,BUYER_COMMENTS VARCHAR(255),BOOKING_STATUS VARCHAR(100),YEAR INT,MONTH INT ,QUARTER VARCHAR(20))"
    Query3=f'CREATE TABLE {table_name}{table_declaration }'
    cursor.execute(Query3)
    connection.commit()
    print('Table created successfully')

    # # 'Insertion of data into table
    
    table_type_declaration ="(Property_ID,MICRO_MARKET,DEVELOPER_NAME,UNIT_SIZE_SQFT,CONFIGURATION,TICKET_PRICE_CR,TRANSACTION_TYPE,BUYER_TYPE,PURCHASE_QUARTER,CONNECTIVITY_SCORE,AMENITY_SCORE,POSSESSION_STATUS,SALES_CHANNEL,NRI_BUYER,LOCALITY_INFRA_SCORE,AVG_TRAFFIC_TIME_MIN,BUYER_COMMENTS,BOOKING_STATUS,YEAR,MONTH,QUARTER) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
    cols = "`,`".join([str(i) for i in df.columns.tolist()])
    for i, row in df.iterrows():
        sql = f"INSERT INTO {table_name} (`{cols}`) VALUES ({', '.join(['%s'] * len(row))})"
        cursor.execute(sql, tuple(row))
    connection.commit()
    print('Data inserted successfully')
    

except Exception as error:
   print("Error=",error)