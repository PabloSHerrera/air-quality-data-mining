# -*- coding: utf-8 -*-
"""
Data mining project: air quality around the world
Universidad del Valle de Guatemala

@author Pablo Herrera
"""
import pandas as pd

def csv(file):
    return pd.read_csv(file)

newyork = csv("data/newyork.csv")
ukkel = csv("data/ukkel.csv")
madrid = csv("data/madrid.csv")
lisbon = csv("data/lisboa.csv")
lascondes = csv("data/lascondes.csv")
zhuzhou = csv("data/zhuzhou.csv")
beijing = csv("data/beijing.csv")
tokyo = csv("data/tokyo.csv")
xingin = csv("data/xingin.csv")
saopaulo = csv("data/saopaulo.csv")
paris = csv("data/paris.csv")
guadalajara = csv("data/guadalajara.csv")
ahmedabad = csv("data/ahmedabad.csv")
london = csv("data/london.csv")
toronto = csv("data/toronto.csv")
houston = csv("data/houston.csv")
karamay = csv("data/karamay.csv")

#------------------------------------------------------------------------------
#Name of each city
NewYork = ['New York' for i in range(newyork.shape[0])]
Ukkel = ['Ukkel' for i in range(ukkel.shape[0])]
Madrid = ['Madrid' for i in range(madrid.shape[0])]
Lisbon = ['Lisbon' for i in range(lisbon.shape[0])]
LasCondes = ['Las Condes' for i in range(lascondes.shape[0])]
Zhuzhou = ['Zhuzhou' for i in range(zhuzhou.shape[0])]
Beijing = ['Beijing' for i in range(beijing.shape[0])]
Tokyo = ['Tokyo' for i in range(tokyo.shape[0])]
Xingin = ['Xingin' for i in range(xingin.shape[0])]
SaoPaulo = ['Sao Paulo' for i in range(saopaulo.shape[0])]
Paris = ['Paris' for i in range(paris.shape[0])]
Guadalajara = ['Guadalajara' for i in range(guadalajara.shape[0])]
Ahmedabad = ['Ahmedabad' for i in range(ahmedabad.shape[0])]
London = ['London' for i in range(london.shape[0])]
Toronto = ['Toronto' for i in range(toronto.shape[0])]
Houston = ['Houston' for i in range(houston.shape[0])]
Karamay = ['Karamay' for i in range(karamay.shape[0])]

#------------------------------------------------------------------------------
#Add the city name to each dataframe
newyork.insert(0,'City',NewYork)
ukkel.insert(0,'City',Ukkel)
madrid.insert(0,'City',Madrid)
lisbon.insert(0,'City',Lisbon)
lascondes.insert(0,'City',LasCondes)
zhuzhou.insert(0,'City',Zhuzhou)
beijing.insert(0,'City',Beijing)
tokyo.insert(0,'City',Tokyo)
xingin.insert(0,'City',Xingin)
saopaulo.insert(0,'City',SaoPaulo)
paris.insert(0,'City',Paris)
guadalajara.insert(0,'City',Guadalajara)
ahmedabad.insert(0,'City',Ahmedabad)
london.insert(0,'City',London)
toronto.insert(0,'City',Toronto)
houston.insert(0,'City',Houston)
karamay.insert(0,'City',Karamay)
#-----------------------------------------------------------------------------
#Keep only the year in the date column, instead of year, month and day

variables = [newyork,madrid,lisbon,lascondes,zhuzhou,beijing,tokyo,xingin,saopaulo,paris,guadalajara,ahmedabad,london,toronto,houston,karamay]

for i in variables:
    i['date'] = pd.to_datetime(i['date'])
    i['date'] = i['date'].dt.year

#------------------------------------------------------------------------------
#Keep the same variables for every city 
city = []
year = []
pm25 = []
o3 = []
no2 = []
pm25_category = [] 

for variable in variables:
    city.extend(variable['City'].tolist())
    year.extend(variable['date'].tolist())
    pm25.extend(variable[newyork.columns.tolist()[2]].tolist())
    o3.extend(variable[newyork.columns.tolist()[3]].tolist())
    no2.extend(variable[newyork.columns.tolist()[4]].tolist())

pm25 = [float(element.strip()) if element.strip() else float('nan') for element in pm25]
o3 = [float(element.strip()) if element.strip() else float('nan') for element in o3]
no2 = [float(element.strip()) if element.strip() else float('nan') for element in no2]

for i in pm25:
    if 0 <= i <= 12.0:
        pm25_category.append('Good')
    elif 12.0 < i < 35.5:
        pm25_category.append('Moderate')
    elif 35.5 <= i < 55.4:
        pm25_category.append('Unhealthy for sensitive groups')
    elif 55.5 <= i < 150.4:
        pm25_category.append('Unhealthy')
    elif 150.5 <= i < 250.4:
        pm25_category.append('Very unhealthy')
    elif i >= 250.5:
        pm25_category.append('Hazardous')
    else:
        pm25_category.append("No record")
        
numeric_data = pd.DataFrame({'PM2.5':pm25,'O3':o3,'NO2':no2})
AQI = numeric_data.max(axis=1).tolist()
#-----------------------------------------------------------------------------

df = pd.DataFrame({'City':city,'Year':year,'O3':o3,'NO2':no2,'PM2.5':pm25,'AQI value': AQI,'AQI category': pm25_category})
print(df)
