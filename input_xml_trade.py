#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Jul 18 20:32:34 2024

@author: haozheyang
"""

# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import xml.etree.ElementTree as ET
import numpy as np
import pandas as pd
import random
import os

# set path here
os.chdir('/Users/hy4174/Documents/GitHub/GCAM_USA')


def pathGen(fn):
    path = []
    it = ET.iterparse(fn, events=('start', 'end'))
    for evt, el in it:
        if evt == 'start':
            path.append(el.tag)
            yield '/'.join(path)
        else:
            path.pop()

#set your GCAM path here            
share_path='/Users/hy4174/Documents/gcam-v8.2/input/' 


#%% case and stop year


stop_year=2050

#%%change file
case_id=['Tariff']
case_number=len(case_id)
#%%
from input_function import itc_function, capital_function

# itc output file path
itc_path=share_path + 'policy_base/itc_base.xml'
itc_output_path=share_path+'policy_change/itc_change_'

capital_path=share_path + 'policy_base/cost_base.xml'
capital_output_path=share_path+'policy_change/capital_change_'

#technology you want to include
itc_technology=[  
                'PV_int',
                'PV_peak',
                'PV_subpeak',
                'rooftop_pv', 
                'PV_base_storage',
                'wind_base',
                'wind_base_storage',
                'wind_base_offshore',  
                #'battery'
                ]
capital_technology = itc_technology

#relative cost change 
# the cost change here corresponds to technology in itc_technology
'''
cost={
      'US':[1.06, 1.06, 1.06, 1.03],
      'Tariff': [1.09, 1.09, 1.09, 1.05],
      'Freer':  [0.9,  0.9,  0.9,  0.95],
      'China': [0.88, 0.88,  0.88, 0.94]
      }
'''
#data
cost = {}
for case in case_id:
    cost [case]= pd.read_excel('technology.xlsx', sheet_name = case, index_col=0)

model_year=np.arange(2025,2055,5)

scenario={}

# this is used for data simulation
for i in case_id:
    technology = cost[i].columns
    data=pd.DataFrame({
        '2025': cost[i].loc[2025,technology],
        '2030': cost[i].loc[2030,technology],
        '2035': cost[i].loc[2035,technology],
        '2040': cost[i].loc[2040,technology],
        '2045': cost[i].loc[2045,technology],
        '2050': cost[i].loc[2050,technology]
        },
        index=technology)

    scenario.update({str(i):data})

#for pth in pathGen(share_path + itc_path):
#    print(pth)

#itc_function(itc_path,itc_output_path,itc_technology,case_number,case_id, scenario, stop_year)
capital_function(capital_path,capital_output_path,case_number,case_id, scenario, stop_year)
#%%car, simplified car function
from input_function import car_function_new

car_path = share_path + 'policy_base/transport_base.xml'
car_output_path=share_path+'policy_change/car_change_'

car_function_new(car_path,car_output_path,case_number,case_id, scenario, stop_year)
#%%
#sensitivity test in innovation and cost of capital

case_base='Tariff_base'

cost= pd.read_excel('technology.xlsx', sheet_name = case_base, index_col=0)

cost_of_capital_power = {
    '1': 1.11,
    '2': 1.22,
    '3': 1.34,
    '4': 1.46,
    '5': 1.58,
    }

cost_of_capital_car = {
    '1': 1.07,
    '2': 1.15,
    '3': 1.22,
    '4': 1.30,
    '5': 1.38,
    }

innovation_power = {
    'lowest':{'2035': 0.87,'2040': 0.82, '2045': 0.85, '2050': 0.88},
    'low':{'2035': 0.93,'2040': 0.88, '2045': 0.90, '2050': 0.92},
    'default':{'2035': 1,'2040': 1, '2045': 1, '2050': 1},
    'medium':{'2035': 1.1,'2040': 1.07, '2045': 1.07, '2050': 1.07},
    'high':{'2035': 1.21,'2040': 1.15, '2045': 1.14, '2050': 1.14},
    'higher':{'2035': 1.31,'2040': 1.22, '2045': 1.22, '2050': 1.21},
    'highest':{'2035': 1.42,'2040': 1.30, '2045': 1.29, '2050': 1.28},
    }


innovation_car = {
    'lowest':{'2035':0.89, '2040':0.90, '2045':0.91, '2050':0.92},
    'low':   {'2035':0.94, '2040':0.95, '2045':0.95, '2050':0.96},
    'default':{'2035':1, '2040':1, '2045':1, '2050':1},
    'medium':{'2035': 1.1,'2040': 1.02, '2045': 1.02, '2050': 1.03},
    'high':{'2035':1.01, '2040':1.04, '2045':1.05, '2050':1.07},
    'higher':{'2035': 1.02,'2040': 1.07, '2045': 1.08, '2050': 1.1},
    'highest':{'2035':1.03, '2040':1.09, '2045':1.1, '2050':1.14},
    }

case_number= 35
case_id = []
for capital_scenario in ['1','2','3','4','5']:
    for innovation_scenario in ['lowest','low','default','medium','high','higher','highest']:
        name = '_'.join(['Chaos_enduring',capital_scenario,innovation_scenario])
        case_id.append(name)

scenario={}
for capital_scenario in ['1','2','3','4','5']:
    for innovation_scenario in ['lowest','low','default','medium','high','higher','highest']:
        technology =  cost.columns
        data=pd.DataFrame({
                '2025': cost.loc[2025,technology],
                '2030': cost.loc[2030,technology],
                '2035': cost.loc[2035,technology],
                '2040': cost.loc[2040,technology],
                '2045': cost.loc[2045,technology],
                '2050': cost.loc[2050,technology]
                },
            index=technology)

        for year in ['2025','2030']:
            data.loc[['PV_int','PV_subpeak','PV_peak','rooftop_pv'],year] = data.loc[['PV_int','PV_subpeak','PV_peak','rooftop_pv'],year]*\
                cost_of_capital_power[capital_scenario]
                    
            data.loc['BEV',year] = data.loc['BEV',year]*\
                cost_of_capital_car[capital_scenario]
        
        for year in ['2035','2040','2045','2050']:
            data.loc[['PV_int','PV_subpeak','PV_peak','rooftop_pv'],year] = data.loc[['PV_int','PV_subpeak','PV_peak','rooftop_pv'],year]*\
                cost_of_capital_power[capital_scenario]*\
                innovation_power[innovation_scenario][year]
                    
            data.loc['BEV',year] = data.loc['BEV',year]*\
                cost_of_capital_car[capital_scenario]*\
                innovation_car[innovation_scenario][year]
        

        scenario.update({'_'.join(['Chaos_enduring',capital_scenario, innovation_scenario]):data})

        #for pth in pathGen(share_path + itc_path):
        #    print(pth)

        #itc_function(itc_path,itc_output_path,itc_technology,case_number,case_id, scenario, stop_year)
capital_function(capital_path,capital_output_path,case_number,case_id, scenario, stop_year)
car_function_new(car_path,car_output_path,case_number,case_id, scenario, stop_year)
#%%

#sensitivity test in innovation and cost of capital

case_base='Tariff'

cost= pd.read_excel('technology.xlsx', sheet_name = case_base, index_col=0)

cost_of_capital_power = {
    '1': 1.11,
    '2': 1.22,
    '3': 1.34,
    '4': 1.46,
    '5': 1.58,
    }

cost_of_capital_car = {
    '1': 1.07,
    '2': 1.15,
    '3': 1.22,
    '4': 1.30,
    '5': 1.38,
    }

innovation_power = {
    'lowest':{'2035': 0.87,'2040': 0.82, '2045': 0.85, '2050': 0.88},
    'low':{'2035': 0.93,'2040': 0.88, '2045': 0.90, '2050': 0.92},
    'default':{'2035': 1,'2040': 1, '2045': 1, '2050': 1},
    'medium':{'2035': 1.1,'2040': 1.07, '2045': 1.07, '2050': 1.07},
    'high':{'2035': 1.21,'2040': 1.15, '2045': 1.14, '2050': 1.14},
    'higher':{'2035': 1.31,'2040': 1.22, '2045': 1.22, '2050': 1.21},
    'highest':{'2035': 1.42,'2040': 1.30, '2045': 1.29, '2050': 1.28},
    }


innovation_car = {
    'lowest':{'2035':0.89, '2040':0.90, '2045':0.91, '2050':0.92},
    'low':   {'2035':0.94, '2040':0.95, '2045':0.95, '2050':0.96},
    'default':{'2035':1, '2040':1, '2045':1, '2050':1},
    'medium':{'2035': 1.1,'2040': 1.02, '2045': 1.02, '2050': 1.03},
    'high':{'2035':1.01, '2040':1.04, '2045':1.05, '2050':1.07},
    'higher':{'2035': 1.02,'2040': 1.07, '2045': 1.08, '2050': 1.1},
    'highest':{'2035':1.03, '2040':1.09, '2045':1.1, '2050':1.14},
    }

case_number= 35
case_id = []
for capital_scenario in ['1','2','3','4','5']:
    for innovation_scenario in ['lowest','low','default','medium','high','higher','highest']:
        name = '_'.join(['Chaos_transient',capital_scenario,innovation_scenario])
        case_id.append(name)

scenario={}
for capital_scenario in ['1','2','3','4','5']:
    for innovation_scenario in ['lowest','low','default','medium','high','higher','highest']:
        technology =  cost.columns
        data=pd.DataFrame({
                '2025': cost.loc[2025,technology],
                '2030': cost.loc[2030,technology],
                '2035': cost.loc[2035,technology],
                '2040': cost.loc[2040,technology],
                '2045': cost.loc[2045,technology],
                '2050': cost.loc[2050,technology]
                },
            index=technology)

        for year in ['2025','2030']:
            data.loc[['PV_int','PV_subpeak','PV_peak','rooftop_pv'],year] = data.loc[['PV_int','PV_subpeak','PV_peak','rooftop_pv'],year]*\
                cost_of_capital_power[capital_scenario]
                    
            data.loc['BEV',year] = data.loc['BEV',year]*\
                cost_of_capital_car[capital_scenario]
        '''
        for year in ['2035','2040','2045','2050']:
            data.loc[['PV_int','PV_subpeak','PV_peak','rooftop_pv'],year] = data.loc[['PV_int','PV_subpeak','PV_peak','rooftop_pv'],year]*\
                cost_of_capital_power[capital_scenario]*\
                innovation_power[innovation_scenario][year]
                    
            data.loc['BEV',year] = data.loc['BEV',year]*\
                cost_of_capital_car[capital_scenario]*\
                innovation_car[innovation_scenario][year]
        '''

        scenario.update({'_'.join(['Chaos_transient',capital_scenario, innovation_scenario]):data})

        #for pth in pathGen(share_path + itc_path):
        #    print(pth)

        #itc_function(itc_path,itc_output_path,itc_technology,case_number,case_id, scenario, stop_year)
capital_function(capital_path,capital_output_path,case_number,case_id, scenario, stop_year)
car_function_new(car_path,car_output_path,case_number,case_id, scenario, stop_year)

#%%
case_base='Tariff'

cost= pd.read_excel('technology.xlsx', sheet_name = case_base, index_col=0)


innovation_power = {
    'lowest':{'2035': 0.87,'2040': 0.82, '2045': 0.85, '2050': 0.88},
    'low':{'2035': 0.93,'2040': 0.88, '2045': 0.90, '2050': 0.92},
    'default':{'2035': 1,'2040': 1, '2045': 1, '2050': 1},
    'medium':{'2035': 1.1,'2040': 1.07, '2045': 1.07, '2050': 1.07},
    'high':{'2035': 1.21,'2040': 1.15, '2045': 1.14, '2050': 1.14},
    'higher':{'2035': 1.31,'2040': 1.22, '2045': 1.22, '2050': 1.21},
    'highest':{'2035': 1.42,'2040': 1.30, '2045': 1.29, '2050': 1.28},
    }


innovation_car = {
    'lowest':{'2035':0.89, '2040':0.90, '2045':0.91, '2050':0.92},
    'low':   {'2035':0.94, '2040':0.95, '2045':0.95, '2050':0.96},
    'default':{'2035':1, '2040':1, '2045':1, '2050':1},
    'medium':{'2035': 1.1,'2040': 1.02, '2045': 1.02, '2050': 1.03},
    'high':{'2035':1.01, '2040':1.04, '2045':1.05, '2050':1.07},
    'higher':{'2035': 1.02,'2040': 1.07, '2045': 1.08, '2050': 1.1},
    'highest':{'2035':1.03, '2040':1.09, '2045':1.1, '2050':1.14},
    }

case_number= 7
case_id = []

for innovation_scenario in ['lowest','low','default','medium','high','higher','highest']:
    name = '_'.join(['Tariff', innovation_scenario])
    case_id.append(name)

scenario={}

for innovation_scenario in ['lowest','low','default','medium','high','higher','highest']:
    technology =  cost.columns
    data=pd.DataFrame({
            '2025': cost.loc[2025,technology],
            '2030': cost.loc[2030,technology],
            '2035': cost.loc[2035,technology],
            '2040': cost.loc[2040,technology],
            '2045': cost.loc[2045,technology],
            '2050': cost.loc[2050,technology]
            },
        index=technology)
    
    for year in ['2035','2040','2045','2050']:
        data.loc[['PV_int','PV_subpeak','PV_peak','rooftop_pv'],year] = data.loc[['PV_int','PV_subpeak','PV_peak','rooftop_pv'],year]*\
            innovation_power[innovation_scenario][year]
                
        data.loc['BEV',year] = data.loc['BEV',year]*\
            innovation_car[innovation_scenario][year]
    

    scenario.update({'_'.join(['Tariff', innovation_scenario]):data})

    #for pth in pathGen(share_path + itc_path):
    #    print(pth)

    #itc_function(itc_path,itc_output_path,itc_technology,case_number,case_id, scenario, stop_year)
capital_function(capital_path,capital_output_path,case_number,case_id, scenario,  stop_year)
car_function_new(car_path,car_output_path,case_number,case_id, scenario, stop_year)


#%%care
'''
from input_function import car_function

car_path = share_path + 'policy_base/transport_base.xml'
car_output_path=share_path+'policy_change/car_change_'

car_technology={'supplysector': 'trn_pass_road_LDV_4W', 
                'tranSubsector': 'Car',
                'stub-technology':'BEV'}



# relative change in the non-energy input for car

cost_car = {}
for case in case_id:
    cost_car[case]=cost[case][['BEV']] 
    cost_car[case]['BEV'] = (cost_car[case]['BEV'] -1)* base_cost
    
    

#data
scenario_car={}

# this is used for data simulation
for i in case_id:
    data_car=pd.DataFrame(
        {
        '2020': cost_car[i].loc[2020],
        '2025': cost_car[i].loc[2025],
        '2030': cost_car[i].loc[2030],
        '2035': cost_car[i].loc[2035],
        '2040': cost_car[i].loc[2040],
        '2045': cost_car[i].loc[2045],
        '2050': cost_car[i].loc[2050]
        }
        )

    scenario_car.update({str(i):data_car})

car_function(car_path,car_output_path,car_technology,case_number,case_id, scenario_car, stop_year)


large_car_output_path=share_path+'policy_change/largecar_change_'

large_car_technology={'supplysector': 'trn_pass_road_LDV_4W', 
                'tranSubsector': 'Large Car and Truck',
                'stub-technology':'BEV'}

base_cost_large =[0.4032,
                0.3718,
                0.3404,
                0.3404,
                0.3404,
                0.3404,
                0.3404]

cost_car_large = {}
for case in case_id:
    cost_car_large[case]=cost[case][['BEV']] 
    cost_car_large[case]['BEV'] = (cost_car_large[case]['BEV'] -1)* base_cost_large
    
    
#data
scenario_large_car={}

# this is used for data simulation
for i in case_id:
    data_large_car=pd.DataFrame({
        '2020': cost_car_large[i].loc[2020],
        '2025': cost_car_large[i].loc[2025],
        '2030': cost_car_large[i].loc[2030],
        '2035': cost_car_large[i].loc[2035],
        '2040': cost_car_large[i].loc[2040],
        '2045': cost_car_large[i].loc[2045],
        '2050': cost_car_large[i].loc[2050]
        }
        )

    scenario_large_car.update({str(i):data_large_car})

car_function(car_path,large_car_output_path,large_car_technology,case_number,case_id, scenario_large_car, stop_year)
'''
    
#%% 
base_2025 = 169707.689/1.58/10**9*1.0551 * 0.94
base_2030 = 169707.689/1.58/10**9*1.0551 * 0.94
base = 10
tr_base_all = [base_2025, base_2030, base*10**9, base*10**9, base*10**9, base*10**9, base*10**9]
stop_year=2050
from input_function import tr_investment_pathway_function, ele_investment_pathway_function, ele_fossil_investment_pathway_function
tr_input_path ='/Users/hy4174/Documents/gcam-v8.2/input/gcamdata/xml/transportation_USA_CORE.xml'
tr_phase_output_path ='/Users/hy4174/Documents/gcam-v8.2/input/policy_change/'
tr_phase_output_name = "tr_EV.xml"

tr_investment_pathway_function(tr_input_path, tr_phase_output_path, tr_phase_output_name, stop_year, tr_base_all)
  

pv_2025 =  0.4 * 1.05*0.73
pv_2030 =  0.4 * 1.05*0.73
pv=1
segment = ['intermediate generation','subpeak generation','peak generation']
technology = 'solar'
tech_name = 'pv'
pv_base_all = [pv_2025, pv_2030, pv*10**3, pv*10**3, pv*10**3, pv*10**3, pv*10**3]
ele_input_path = '/Users/hy4174/Documents/gcam-v8.2/input/gcamdata/xml/elec_segments_water_USA.xml'
ele_phase_output_path ='/Users/hy4174/Documents/gcam-v8.2/input/policy_change/'
ele_phase_output_name = "ele_PV.xml"
ele_investment_pathway_function(ele_input_path, ele_phase_output_path, ele_phase_output_name, stop_year, pv_base_all, segment, technology, tech_name)

pv_rooftop_2025 = 0.0598*0.73
pv_rooftop_2030 = 0.1488*0.73
pv_rooftop = 1
rooftop_base_all = [pv_rooftop_2025, pv_rooftop_2030, pv_rooftop*10**3, pv_rooftop*10**3, pv_rooftop*10**3, pv_rooftop*10**3, pv_rooftop*10**3]
segment = ['elect_td_bld']
technology = 'rooftop_pv'
tech_name = 'rooftop_pv'
ele_input_path = '/Users/hy4174/Documents/gcam-v8.2/input/gcamdata/xml/elec_segments_water_USA.xml'
ele_phase_output_path ='/Users/hy4174/Documents/gcam-v8.2/input/policy_change/'
ele_phase_output_name = "rooftop_PV.xml"
ele_investment_pathway_function(ele_input_path, ele_phase_output_path, ele_phase_output_name, stop_year, rooftop_base_all, segment, technology, tech_name)

pv_storage = 0.001
pv_storage_base_all = [pv_storage, pv_storage*10**3, pv_storage*10**3, pv_storage*10**3, pv_storage*10**3, pv_storage*10**3, pv_storage*10**3]
segment = ['base load generation']
technology = 'solar'
tech_name = 'pv_storage'
ele_input_path = '/Users/hy4174/Documents/gcam-v6.0/input/gcamdata/xml/elec_segments_water_USA.xml'
ele_phase_output_path ='/Users/hy4174/Documents/gcam-v6.0/input/policy_change/'
ele_phase_output_name = "ele_PV_storage.xml"
ele_investment_pathway_function(ele_input_path, ele_phase_output_path, ele_phase_output_name, stop_year, pv_storage_base_all, segment, technology, tech_name)

gas = 0.001
segment = ['base load generation','intermediate generation','subpeak generation','peak generation']
gas_base_all = [gas, gas*10**3, gas*10**3, gas*10**3, gas*10**3, gas*10**3, gas*10**3]
technology = 'gas'
tech_name = 'CC'
stub_technology = ['gas (CC)', 'gas (CC CCS)']
ele_input_path = '/Users/hy4174/Documents/gcam-v6.0/input/gcamdata/xml/elec_segments_water_USA.xml'
ele_phase_output_path ='/Users/hy4174/Documents/gcam-v6.0/input/policy_change/'
ele_phase_output_name = "ele_gas_CC.xml"
ele_fossil_investment_pathway_function(ele_input_path, ele_phase_output_path, ele_phase_output_name, stop_year, gas_base_all, segment, technology, stub_technology, tech_name)

gas = 0
segment = ['subpeak generation','peak generation']
gas_base_all = [gas, gas*10**3, gas*10**3, gas*10**3, gas*10**3, gas*10**3, gas*10**3]
technology = 'gas'
tech_name = 'CT'
stub_technology = ['gas (steam/CT)'] 
ele_input_path = '/Users/hy4174/Documents/gcam-v6.0/input/gcamdata/xml/elec_segments_water_USA.xml'
ele_phase_output_path ='/Users/hy4174/Documents/gcam-v6.0/input/policy_change/'
ele_phase_output_name = "ele_gas_steam.xml"
ele_fossil_investment_pathway_function(ele_input_path, ele_phase_output_path, ele_phase_output_name, stop_year, gas_base_all, segment, technology, stub_technology,tech_name)

