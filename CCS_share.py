#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Jan  8 13:11:51 2025

@author: hy4174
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

from input_function import share_function, share_en_function, share_h2_function, bio_constraint_function, constraint_en_function

# output file path

share_share_path=share_path + 'policy_base/share_USA_base.xml'
share_output_path=share_path+'policy_change/'


output_name = "elec_wo_CCS.xml"
share_function(share_share_path,share_output_path, output_name, stop_year)


share_en_path=share_path + 'policy_base/en_transformation_share_base.xml'
share_en_output_path=share_path+'policy_change/'
output_en_name = "en_transformation_wo_CCS.xml"
share_en_function(share_en_path,share_en_output_path, output_en_name, stop_year)

share_h2_path=share_path + 'policy_base/H2_share_base.xml'
share_h2_output_path=share_path+'policy_change/'
output_h2_name = "H2_wo_CCS.xml"
share_h2_function(share_h2_path,share_h2_output_path, output_h2_name, stop_year)
# biomass constraint
bio_path=share_path + 'policy_base/regional_biomass_constraint.xml'
bio_output_path=share_path+'policy_change/'
output_bio_name = "regional_biomass_constraint.xml"
bio_constraint_function(bio_path,bio_output_path, output_bio_name, stop_year)

#constraint biomass liquid
share_en_path=share_path + 'gcamdata/xml/en_transformation_USA.xml'
share_en_output_path=share_path+'policy_change/'
output_en_name = "en_transformation_oil.xml"
constraint_en_function(share_en_path,share_en_output_path, output_en_name, stop_year)



#%% constraint Power CO2
from input_function import power_constraint_function


share_power_path=share_path + 'policy_base/constraint_base.xml'
share_output_path=share_path+'policy_change/'


output_name = "constraint_power.xml"
power_constraint_function(share_power_path,share_output_path, output_name, stop_year)

share_power_path=share_path + 'policy_base/constraint_all_base.xml'
output_name = "constraint_all_power.xml"
power_constraint_function(share_power_path,share_output_path, output_name, stop_year)

output_name = "constraint_power.xml"
share_power_path=share_path + 'policy_base/power_constraint_base.xml'
share_output_path=share_path+'policy_change/'


#%%
from input_function import cost_of_capital_function

origin_power_path=share_path + 'gcamdata/xml/elec_segments_water_USA.xml'
share_output_path=share_path+'gcamdata/xml/'
output_name = "elec_segments_water_USA_power.xml"

cost_of_capital_function(origin_power_path,share_output_path, output_name, stop_year)


#%%
from input_function import ghg_oil_link_function, ghg_luc_link_function

link_input_path ='/Users/hy4174/Documents/gcam-v8.2/input/policy/paper2/GHG_link_USA_oil_template.xml'
link_output_path ='/Users/hy4174/Documents/gcam-v8.2/input/policy/paper2/'
output_link_name = "GHG_link_USA_oil.xml"

ratio_2040 = 0.96
ratio_2045 = 0.82
ratio_2050 = 0.62

ghg_oil_link_function(link_input_path,link_output_path,output_link_name,stop_year, ratio_2040, ratio_2045, ratio_2050)

link_input_path  = "/Users/hy4174/Documents/gcam-v8.2/input/policy/paper2/GHG_link_template.xml"
output_link_name = "GHG_link.xml"
ghg_luc_link_function(link_input_path,link_output_path,output_link_name,stop_year)

link_input_path  = "/Users/hy4174/Documents/gcam-v8.2/input/policy/paper2/GHG_link_energy_template.xml"
output_link_name = "GHG_link_energy.xml"
ghg_luc_link_function(link_input_path,link_output_path,output_link_name,stop_year)
#%%create CO2_USA
from input_function import en_CO2_function, en_all_CO2_function,  transport_LDV_CO2_function, building_CO2_function, industry_CO2_function, power_constraint_origin_function
from input_function import cement_CO2_function, H2_CO2_function,  fert_CO2_function, biomass_CO2_function, distribution_CO2_function, DAC_CO2_function

origin_power_path=share_path + 'gcamdata/xml/elec_segments_water_USA_power.xml'
output_name = "elec_segments_water_USA_power.xml"
power_constraint_origin_function(origin_power_path,share_output_path, output_name, stop_year)


en_transformation_path = share_path + 'gcamdata/xml/en_transformation_USA.xml'
en_output_name = "en_transformation_USA_CO2.xml"
en_CO2_function(en_transformation_path,share_output_path, en_output_name, stop_year)
    
en_all_transformation_path = share_path + 'gcamdata/xml/en_transformation.xml'
en_all_output_name = "en_transformation_CO2.xml"
en_all_CO2_function(en_all_transformation_path,share_output_path, en_all_output_name, stop_year)

trans_path = share_path + 'gcamdata/xml/transportation_USA_CORE.xml'
trans_output_name = "transportation_USA_CO2.xml"
transport_LDV_CO2_function(trans_path,share_output_path,trans_output_name, stop_year)

building_path = share_path + 'gcamdata/xml/building_USA.xml'
building_output_name = "building_USA_CO2.xml"
building_CO2_function(building_path,share_output_path,building_output_name, stop_year)

industry_path = share_path + 'gcamdata/xml/industry_USA.xml'
industry_output_name = "industry_USA_CO2.xml"
industry_CO2_function(industry_path,share_output_path, industry_output_name, stop_year)

cement_path= share_path + 'gcamdata/xml/cement_USA.xml'
cement_output_name = 'cement_USA_CO2.xml'
cement_CO2_function(cement_path,share_output_path, cement_output_name, stop_year)

fert_path= share_path + 'gcamdata/xml/Fert_USA.xml'
fert_output_name = 'Fert_USA_CO2.xml'
fert_CO2_function(fert_path,share_output_path, fert_output_name, stop_year)

H2_path= share_path + 'gcamdata/xml/hydrogen_USA.xml'
H2_output_name = 'H2_USA_CO2.xml'
H2_CO2_function(H2_path,share_output_path, H2_output_name, stop_year)

biomass_path= share_path + 'gcamdata/xml/regional_biomass_USA.xml'
biomass_output_name = 'regional_biomass_USA_CO2.xml'
biomass_CO2_function(biomass_path,share_output_path, biomass_output_name, stop_year)

distribution_path= share_path + 'gcamdata/xml/en_distribution.xml'
distribution_output_name = 'en_distribution_CO2.xml'
distribution_CO2_function(distribution_path,share_output_path, distribution_output_name, stop_year)

dac_path= share_path + 'gcamdata/xml/dac_USA_ssp3.xml'
dac_output_name = 'dac_CO2.xml'
DAC_CO2_function(dac_path,share_output_path, dac_output_name, stop_year)
#%%
start_year=2020
stop_year=2050
elec_path = share_path + 'gcamdata/xml/elec_segments_water_USA.xml'
elec_output_path = share_path + 'gcamdata/xml/elec_segments_water_USA_new.xml'
technology_cost = pd.read_excel('/Users/hy4174/Documents/GitHub/GCAM_USA/cost_comparison.xlsx', sheet_name = 'technology_cost')
