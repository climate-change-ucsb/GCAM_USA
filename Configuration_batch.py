#!/usr/bin/env python
# coding: utf-8

# # Ensemble Configurations: 
# # Date: 11th May, 2023



# In[17]:


import xml.etree.ElementTree as ET
# documentation: https://docs.python.org/3/library/xml.etree.elementtree.html
import pandas as pd



# In[18]:


# define path variables to use for factor arrays and output paths
path = '../input/'

pathPolicy = path + 'policy_change/'

pathStick = path + 'policy/paper2/'

write_path = '/Users/hy4174/Documents/gcam-v8.2/exe/trade/batch/'

data_path = '/scratch/gpfs/WEIPENG/Haozhe_Yang/trade/batch/'

# to combine similar arrays, use np.column_stack((array1,array2)), but be careful of indexing afterwards


# ### Base Config File

# In[19]:
for capital_scenario in ['1','2','3','4','5']:
    for innovation_scenario in ['lowest','low','default','medium','high','higher','highest']:    
        # using xml.etree.ElementTree, read in base configuration file, parse, and find ScenarioComponents child
        tree=ET.parse('/Users/hy4174/Documents/gcam-v8.2/exe/trade/ref.xml')
        root=tree.getroot() # root can be indexed normally, for example try root[0][11].text
        # ### Factor Arrays
        scenario_name = 'chaos_enduring_'+ capital_scenario + '_' + innovation_scenario
    
        root[2][0].text = scenario_name 
        root[0][4].text = data_path + scenario_name 
    
        scenComp=root.find('ScenarioComponents')
    
        power_file = 'capital_change_Chaos_enduring_'+ capital_scenario + '_' + innovation_scenario + '.xml'
        power_path = pathPolicy + power_file
        power_name = 'ele'
        
        power=ET.SubElement(scenComp, 'Value')
        power.attrib={'name': power_name}
        power.text= power_path            
        power.tail = '\n             '
        
        car_file = 'car_change_Chaos_enduring_'+ capital_scenario + '_' + innovation_scenario + '.xml'
        car_path = pathPolicy + car_file
        car_name = 'car'
        
        car=ET.SubElement(scenComp, 'Value')
        car.attrib={'name': car_name}
        car.text= car_path            
        car.tail = '\n             '     
        
            
        # Write new xml using tree.write()
        tree.write(write_path+ scenario_name+'.xml')
        
#%%     
for capital_scenario in ['1','2','3','4','5']:
    for innovation_scenario in ['lowest','low','default','medium','high','higher','highest']:    
        
        tree=ET.parse('/Users/hy4174/Documents/gcam-v8.2/exe/trade/ref_stick.xml')
        root=tree.getroot() # root can be indexed normally, for example try root[0][11].text
        # ### Factor Arrays
        scenario_name = '_'.join(['chaos_enduring', capital_scenario , innovation_scenario, 'stick'])
    
        root[2][0].text = scenario_name 
        root[0][4].text = data_path + scenario_name 
    
        scenComp=root.find('ScenarioComponents')
    
        power_file = 'capital_change_Chaos_enduring_'+ capital_scenario + '_' + innovation_scenario + '.xml'
        power_path = pathPolicy + power_file
        power_name = 'ele'
        
        power=ET.SubElement(scenComp, 'Value')
        power.attrib={'name': power_name}
        power.text= power_path            
        power.tail = '\n             '
        
        car_file = 'car_change_Chaos_enduring_'+ capital_scenario + '_' + innovation_scenario + '.xml'
        car_path = pathPolicy + car_file
        car_name = 'car'
        
        car=ET.SubElement(scenComp, 'Value')
        car.attrib={'name': car_name}
        car.text= car_path            
        car.tail = '\n             '
        
        for oil_stick in root.findall(".//Value[@name = 'transport_stick']"):
            oil_stick.text = pathStick + 'states_policy_USA_stick_oil.xml'

        for power_stick in root.findall(".//Value[@name = 'power_stick']"):
            power_stick.text = pathStick + 'states_policy_USA_stick_power.xml'        

        for row_stick in root.findall(".//Value[@name = 'ROW_stick']"):
            row_stick.text = pathStick + 'states_policy_USA_stick.xml'           
        # Write new xml using tree.write()
        tree.write(write_path+ scenario_name+'.xml')
        
#%%

for innovation_scenario in ['lowest','low','default','medium','high','higher','highest']:    
    # using xml.etree.ElementTree, read in base configuration file, parse, and find ScenarioComponents child
    tree=ET.parse('/Users/hy4174/Documents/gcam-v8.2/exe/trade/ref.xml')
    root=tree.getroot() # root can be indexed normally, for example try root[0][11].text
    # ### Factor Arrays
    scenario_name = 'tariff' + '_' + innovation_scenario

    root[2][0].text = scenario_name 
    root[0][4].text = data_path + scenario_name 

    scenComp=root.find('ScenarioComponents')

    power_file = 'capital_change_Tariff' + '_' + innovation_scenario + '.xml'
    power_path = pathPolicy + power_file
    power_name = 'ele'
    
    power=ET.SubElement(scenComp, 'Value')
    power.attrib={'name': power_name}
    power.text= power_path            
    power.tail = '\n             '
    
    car_file = 'car_change_Tariff' + '_' + innovation_scenario + '.xml'
    car_path = pathPolicy + car_file
    car_name = 'car'
    
    car=ET.SubElement(scenComp, 'Value')
    car.attrib={'name': car_name}
    car.text= car_path            
    car.tail = '\n             '     
    
        
    # Write new xml using tree.write()
    tree.write(write_path+ scenario_name+'.xml')
        
#%%     

for innovation_scenario in ['lowest','low','default','medium','high','higher','highest']:    
    
    tree=ET.parse('/Users/hy4174/Documents/gcam-v8.2/exe/trade/ref_stick.xml')
    root=tree.getroot() # root can be indexed normally, for example try root[0][11].text
    # ### Factor Arrays
    scenario_name = '_'.join(['tariff',  innovation_scenario, 'stick'])

    root[2][0].text = scenario_name 
    root[0][4].text = data_path + scenario_name 

    scenComp=root.find('ScenarioComponents')

    power_file = 'capital_change_Tariff' + '_' + innovation_scenario + '.xml'
    power_path = pathPolicy + power_file
    power_name = 'ele'
    
    power=ET.SubElement(scenComp, 'Value')
    power.attrib={'name': power_name}
    power.text= power_path            
    power.tail = '\n             '
    
    car_file = 'car_change_Tariff' + '_' + innovation_scenario + '.xml'
    car_path = pathPolicy + car_file
    car_name = 'car'
    
    car=ET.SubElement(scenComp, 'Value')
    car.attrib={'name': car_name}
    car.text= car_path            
    car.tail = '\n             '
    
    for oil_stick in root.findall(".//Value[@name = 'transport_stick']"):
        oil_stick.text = pathStick + 'states_policy_USA_stick_oil.xml'

    for power_stick in root.findall(".//Value[@name = 'power_stick']"):
        power_stick.text = pathStick + 'states_policy_USA_stick_power.xml'        

    for row_stick in root.findall(".//Value[@name = 'ROW_stick']"):
        row_stick.text = pathStick + 'states_policy_USA_stick.xml'           
    # Write new xml using tree.write()
    tree.write(write_path+ scenario_name+'.xml')
#%%   
for capital_scenario in ['1','2','3','4','5']:
    for stick_scenario in ['low','medium','high']:    
        # using xml.etree.ElementTree, read in base configuration file, parse, and find ScenarioComponents child
        tree=ET.parse('/Users/hy4174/Documents/gcam-v8.2/exe/trade/ref_stick.xml')
        root=tree.getroot() # root can be indexed normally, for example try root[0][11].text
        # ### Factor Arrays
        scenario_name = '_'.join(['chaos_enduring', capital_scenario, 'stick' , stick_scenario])
    
        root[2][0].text = scenario_name 
        root[0][4].text = data_path + scenario_name 
    
        scenComp=root.find('ScenarioComponents')
    
        power_file = 'capital_change_Chaos_enduring_'+ capital_scenario + '_' + 'default' + '.xml'
        power_path = pathPolicy + power_file
        power_name = 'ele'
        
        power=ET.SubElement(scenComp, 'Value')
        power.attrib={'name': power_name}
        power.text= power_path            
        power.tail = '\n             '
        
        car_file = 'car_change_Chaos_enduring_'+ capital_scenario + '_' + 'default' + '.xml'
        car_path = pathPolicy + car_file
        car_name = 'car'
        
        car=ET.SubElement(scenComp, 'Value')
        car.attrib={'name': car_name}
        car.text= car_path            
        car.tail = '\n             '
        
        for oil_stick in root.findall(".//Value[@name = 'transport_stick']"):
            oil_stick.text = '_'.join([pathStick + 'states_policy_USA_stick_oil', stick_scenario])+'.xml'

        for power_stick in root.findall(".//Value[@name = 'power_stick']"):
            power_stick.text = '_'.join([pathStick + 'states_policy_USA_stick_power', stick_scenario])+'.xml'        

        for row_stick in root.findall(".//Value[@name = 'ROW_stick']"):
            row_stick.text = '_'.join([pathStick + 'states_policy_USA_stick' , stick_scenario]) + '.xml'           
        # Write new xml using tree.write()
        tree.write(write_path+ scenario_name+'.xml')
