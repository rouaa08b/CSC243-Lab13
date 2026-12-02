# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 17:02:55 2026

@author: User
"""
try :
    with open ('snacks.txt') as file:
        sold = {}
        kinds ={}
        counter = 0 
        valid_rows =[]
        for line in file :
            line = line.strip()
            if line == '':
                continue
            
            fields = line.split(',')
            try :
                amount = int(fields[2])
            except ValueError:
                continue
            name = fields[0]
            snack = fields[1]
            counter += 1 
            sold[name] = amount
            valid_rows.append([name, snack ,amount])
            names =[]
            names.append(name)
            if snack in kinds:
                kinds[snack] += names
            else :
                kinds[snack] = names
        print(counter)
        print(f'Sold: {sold}')
        print(f'Kinds: {kinds}')
        chips_len = len(kinds['chips'])
        print(chips_len)
        with open('big.txt', 'w') as new_file:
            for row in valid_rows:
                if row[2] >= 3:
                    new_file.write(row[0]+ '\n')       
                
                    
                
                
except FileNotFoundError:
    print("File not found.")

        
