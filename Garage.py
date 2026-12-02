# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 14:57:35 2026

@author: User
"""

class Garage:
    def __init__(self, name, cars=0):
        self.name = name
        self.__cars = cars
        self.__open = False
        self.__moves = 0 
    def get_cars(self):
        return self.__cars
    def get_moves(self):
        return self.__moves
    def is_open(self):
        if self.__open :
            return True 
        return False
    def open_door(self):
        if self.is_open():
            print('Already open.')
        else:
            self.__open = True
            print('Door open.')
    def close_door(self):
        if  not self.is_open() :
            print('Already closed.')
        else:
            self.__open = False
            print('Door closed.')
    def __str__(self):
        d = ''
        if self.__open:
            d = 'open'
        else:
            d = 'closed'
            
        return f'Garage {self.name}: {self.__cars} cars, {d}'
    def __door_ok(self):
        return self.is_open()
    def __space_ok(self, n):
        if self.__cars + n <= 6 :
            return True
        return False
    def __cars_ok(self, n):
        if n <= self.__cars :
            return True 
        return False
    def __ready_in(self, n):
        if self.__door_ok() and self.__space_ok(n):
            return True
        return False
    def can_enter(self, n):
        return self.__ready_in(n)
    def enter(self, n):
        if not n>0:
            print('Invalid number.')
            return False
        elif not self.is_open():
            print('Door closed.')
            return False
        elif not self.__space_ok(n):
            print('Garage full.')
            return False
        self.__cars += n
        self.__moves += 1 
        print(f'In: {n} car(s).')
    def leave(self, n):
        if not n>0:
            print('Invalid number.')
            return False
        elif not self.is_open():
            print('Door closed.')
            return False
        elif not self.__cars_ok(n):
            print('Not enough cars.')
            return False
        self.__cars -= n 
        self.__moves += 1
        print(f'Out: {n} car(s).')
        
        
"""g = Garage("G1", 2)
g.open_door()
print(g.can_enter(1))
print(g.can_enter(5))
g.enter(1)
print(g.get_cars())
print(g.get_moves())
g.enter(4)
g.enter(0)
g.leave(10)
g.leave(2)
print(g.get_cars())
g.leave(2)
g.close_door()
g.enter(1)
g.open_door()
g.open_door()
print(g.get_moves())
print(g)"""

    
                
